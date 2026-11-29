package org.openaerospace.registry.service;

import org.openaerospace.registry.domain.PageResponse;
import org.openaerospace.registry.domain.RepositoryRecord;
import org.openaerospace.registry.repository.RegistryRepository;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

@Service
public class RegistryService {

    /** Whitelist: the only mapped values are used, so the sort key cannot inject SQL. */
    private static final Map<String, String> SORTS = Map.of(
            "name", "repo_name",
            "pushed", "last_pushed",
            "language", "language",
            "license", "license",
            "owner", "owner"
    );

    private final RegistryRepository repository;

    public RegistryService(RegistryRepository repository) {
        this.repository = repository;
    }

    public PageResponse<RepositoryRecord> search(String q, String language, String license,
                                                 String ageUnit, String contributionStatus, Integer recentDays,
                                                 String sort, String dir,
                                                 int page, int size) {
        List<String> where = new ArrayList<>();
        List<Object> params = new ArrayList<>();

        if (q != null && !q.isBlank()) {
            where.add("(full_name LIKE ? OR repo_name LIKE ? OR description LIKE ?)");
            String like = "%" + q.trim() + "%";
            params.add(like);
            params.add(like);
            params.add(like);
        }
        if (language != null && !language.isBlank()) {
            where.add("language = ?");
            params.add(language);
        }
        if (license != null && !license.isBlank()) {
            where.add("license = ?");
            params.add(license);
        }
        if (ageUnit != null && !ageUnit.isBlank()) {
            where.add("age_unit = ?");
            params.add(ageUnit);
        }
        if (contributionStatus != null && !contributionStatus.isBlank()) {
            where.add("contribution_status = ?");
            params.add(contributionStatus);
        }

        String column = SORTS.getOrDefault(sort == null ? "pushed" : sort, "last_pushed");
        String direction = "asc".equalsIgnoreCase(dir) ? "ASC" : "DESC";
        String orderBy = column + " " + direction;
        // nulls last keeps rows without a push date at the bottom in both directions
        if ("last_pushed".equals(column)) {
            orderBy = "IIf(last_pushed IS NULL, 1, 0), last_pushed " + direction;
        }

        List<RepositoryRecord> rows = repository.find(String.join(" AND ", where), params, orderBy);

        // Age is stored as a magnitude plus a unit, so "within N days" is not a SQL
        // predicate; it is applied here, where the conversion is explicit.
        if (recentDays != null && recentDays > 0) {
            int limit = recentDays;
            rows = rows.stream().filter(r -> ageInDays(r) <= limit).toList();
        }

        int safeSize = Math.max(1, Math.min(size, 200));
        int safePage = Math.max(0, page);
        long total = rows.size();
        int from = Math.min(safePage * safeSize, rows.size());
        int to = Math.min(from + safeSize, rows.size());

        return PageResponse.of(rows.subList(from, to), safePage, safeSize, total);
    }

    /** Age converted to days; unknown units fall out of any recent window. */
    private static double ageInDays(RepositoryRecord r) {
        double value = r.ageValue();
        return switch (r.ageUnit() == null ? "" : r.ageUnit()) {
            case "minutes" -> value / 1440.0;
            case "hours" -> value / 24.0;
            case "days" -> value;
            case "weeks" -> value * 7;
            case "months" -> value * 30.44;
            case "years" -> value * 365.25;
            default -> Double.MAX_VALUE;
        };
    }

    public Map<String, Object> filters() {
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("languages", distinct("language"));
        out.put("licenses", distinct("license"));
        out.put("age_units", distinct("age_unit"));
        out.put("contribution_statuses", distinct("contribution_status"));
        return out;
    }

    public Map<String, Object> stats() {
        Map<String, Object> out = new LinkedHashMap<>();
        long total = repository.countAll();
        out.put("total", total);
        out.put("public_count", repository.countWhere("is_public = True"));
        out.put("missing_language", repository.countWhere("language = 'Not specified'"));
        out.put("missing_license", repository.countWhere("license = 'Not specified'"));
        out.put("by_language", pairs(repository.groupBy("language", 10)));
        out.put("by_license", pairs(repository.groupBy("license", 10)));
        out.put("by_age_unit", pairs(repository.groupBy("age_unit", 10)));
        out.put("by_contribution_status", pairs(repository.groupBy("contribution_status", 10)));
        out.put("contribution_open", repository.countWhere("contribution_status = 'open'"));
        out.put("contribution_documented", repository.countWhere("contribution_status = 'documented'"));
        return out;
    }

    private List<String> distinct(String column) {
        return repository.groupBy(column, 500).stream()
                .map(m -> String.valueOf(m.get("k")))
                .sorted(String.CASE_INSENSITIVE_ORDER)
                .toList();
    }

    private List<Map<String, Object>> pairs(List<Map<String, Object>> raw) {
        List<Map<String, Object>> out = new ArrayList<>();
        for (Map<String, Object> m : raw) {
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("label", String.valueOf(m.get("k")));
            item.put("count", ((Number) m.get("c")).longValue());
            out.add(item);
        }
        return out;
    }
}
