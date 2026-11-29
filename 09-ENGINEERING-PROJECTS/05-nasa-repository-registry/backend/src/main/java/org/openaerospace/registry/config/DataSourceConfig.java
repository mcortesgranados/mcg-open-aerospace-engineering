package org.openaerospace.registry.config;

import com.zaxxer.hikari.HikariConfig;
import com.zaxxer.hikari.HikariDataSource;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import javax.sql.DataSource;
import java.io.File;

/**
 * Builds the DataSource explicitly instead of letting Spring Boot auto-configure
 * it from spring.datasource.*.
 *
 * Reason: relaxed binding gives environment variables precedence over
 * application.properties, so an ambient SPRING_DATASOURCE_URL on the machine
 * (verified during development: a MySQL URL belonging to another project)
 * silently replaces the Access URL and the app fails with
 * "Driver ... claims to not accept jdbcUrl". Reading a project-specific
 * property, registry.db.path, makes the connection immune to that.
 */
@Configuration
public class DataSourceConfig {

    private static final Logger log = LoggerFactory.getLogger(DataSourceConfig.class);

    @Bean
    public DataSource dataSource(@Value("${registry.db.path}") String path) {
        File db = new File(path).getAbsoluteFile();
        if (!db.isFile()) {
            throw new IllegalStateException(
                    "Registry database not found at " + db + ". Build it first:\n"
                  + "  python tools/export_nasa_repos.py --org nasa --out db/nasa_github_repositories.csv\n"
                  + "  pwsh -NoProfile -File tools/build_access_db.ps1");
        }

        HikariConfig cfg = new HikariConfig();
        cfg.setJdbcUrl("jdbc:ucanaccess://" + db.getPath().replace('\\', '/'));
        cfg.setDriverClassName("net.ucanaccess.jdbc.UcanaccessDriver");
        cfg.setPoolName("access-registry");
        // UCanAccess mirrors the file into an in-memory HSQLDB per connection, so a
        // large pool costs memory for no throughput gain on a read-only file.
        cfg.setMaximumPoolSize(2);
        cfg.setMinimumIdle(1);
        cfg.setConnectionTimeout(20_000);

        log.info("Registry database: {} ({} KB)", db, db.length() / 1024);
        return new HikariDataSource(cfg);
    }
}
