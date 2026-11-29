package org.openaerospace.registry.repository;

import org.openaerospace.registry.domain.RepositoryRecord;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.stereotype.Repository;

import java.sql.ResultSet;
import java.sql.SQLException;
import java.time.LocalDateTime;
import java.time.LocalDate;
import java.util.List;
import java.util.Map;

/**
 * Read-only access to nasa_github_repositories.
 *
 * Plain JdbcTemplate on purpose: Hibernate has no maintained dialect for Access,
 * and the whole API is a handful of SELECTs. Table and column names are lower
 * case in the database, so no bracket quoting is needed.
 */
@Repository
public class RegistryRepository {

    private static final String TABLE = "nasa_github_repositories";

    private static final String SELECT_COLUMNS =
            "repo_id, full_name, repo_name, owner, language, license, "
          + "age_value, age_unit, is_public, url, description, last_pushed, captured_on, "
          + "has_contributing, has_code_of_conduct, has_governance, guide_source, issues_enabled, "
          + "contribution_score, contribution_status, contribution_checked";

    private static final RowMapper<RepositoryRecord> MAPPER = (ResultSet rs, int i) -> new RepositoryRecord(
            rs.getInt("repo_id"),
            rs.getString("full_name"),
            rs.getString("repo_name"),
            rs.getString("owner"),
            rs.getString("language"),
            rs.getString("license"),
            rs.getInt("age_value"),
            rs.getString("age_unit"),
            rs.getBoolean("is_public"),
            rs.getString("url"),
            rs.getString("description"),
            toDateTime(rs.getTimestamp("last_pushed")),
            toDateTime(rs.getTimestamp("captured_on")),
            rs.getBoolean("has_contributing"),
            rs.getBoolean("has_code_of_conduct"),
            rs.getBoolean("has_governance"),
            rs.getString("guide_source"),
            rs.getBoolean("issues_enabled"),
            rs.getInt("contribution_score"),
            rs.getString("contribution_status"),
            rs.getDate("contribution_checked") == null ? null : rs.getDate("contribution_checked").toLocalDate()
    );

    private final JdbcTemplate jdbc;

    public RegistryRepository(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    /** All rows that satisfy the filters, ordered by the caller's whitelisted column. */
    public List<RepositoryRecord> find(String whereClause, List<Object> params, String orderBy) {
        String sql = "SELECT " + SELECT_COLUMNS + " FROM " + TABLE
                   + (whereClause.isBlank() ? "" : " WHERE " + whereClause)
                   + " ORDER BY " + orderBy;
        return jdbc.query(sql, MAPPER, params.toArray());
    }

    /** Every row, unfiltered. Used by the analytics aggregation. */
    public List<RepositoryRecord> findAll() {
        return jdbc.query("SELECT " + SELECT_COLUMNS + " FROM " + TABLE, MAPPER);
    }

    /** Total rows in the table, ignoring filters. */
    public long countAll() {
        Long n = jdbc.queryForObject("SELECT COUNT(*) FROM " + TABLE, Long.class);
        return n == null ? 0 : n;
    }

    public List<Map<String, Object>> groupBy(String column, int limit) {
        String sql = "SELECT TOP " + limit + " " + column + " AS k, COUNT(*) AS c FROM " + TABLE
                   + " GROUP BY " + column + " ORDER BY COUNT(*) DESC";
        return jdbc.queryForList(sql);
    }

    public long countWhere(String predicate) {
        Long n = jdbc.queryForObject("SELECT COUNT(*) FROM " + TABLE + " WHERE " + predicate, Long.class);
        return n == null ? 0 : n;
    }

    private static LocalDateTime toDateTime(java.sql.Timestamp ts) {
        return ts == null ? null : ts.toLocalDateTime();
    }
}
