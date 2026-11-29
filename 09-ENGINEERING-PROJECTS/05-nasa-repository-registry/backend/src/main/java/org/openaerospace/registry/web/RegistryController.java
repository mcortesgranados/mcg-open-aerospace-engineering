package org.openaerospace.registry.web;

import org.openaerospace.registry.domain.PageResponse;
import org.openaerospace.registry.domain.RepositoryRecord;
import org.openaerospace.registry.service.AnalyticsService;
import org.openaerospace.registry.service.RegistryService;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
@RequestMapping("/api")
public class RegistryController {

    private final RegistryService service;
    private final AnalyticsService analytics;

    public RegistryController(RegistryService service, AnalyticsService analytics) {
        this.service = service;
        this.analytics = analytics;
    }

    /**
     * GET /api/repositories?q=&language=&license=&age_unit=&sort=&dir=&page=&size=
     *
     * sort accepts name | pushed | language | license | owner (whitelisted);
     * anything else falls back to pushed.
     */
    @GetMapping("/repositories")
    public PageResponse<RepositoryRecord> repositories(
            @RequestParam(required = false) String q,
            @RequestParam(required = false) String language,
            @RequestParam(required = false) String license,
            @RequestParam(name = "age_unit", required = false) String ageUnit,
            @RequestParam(name = "contribution_status", required = false) String contributionStatus,
            @RequestParam(name = "recent_days", required = false) Integer recentDays,
            @RequestParam(defaultValue = "pushed") String sort,
            @RequestParam(defaultValue = "desc") String dir,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "25") int size) {
        return service.search(q, language, license, ageUnit, contributionStatus, recentDays, sort, dir, page, size);
    }

    /** Consolidated aggregates for the statistics view. */
    @GetMapping("/analytics")
    public Map<String, Object> analytics() {
        return analytics.analytics();
    }

    @GetMapping("/filters")
    public Map<String, Object> filters() {
        return service.filters();
    }

    @GetMapping("/stats")
    public Map<String, Object> stats() {
        return service.stats();
    }
}
