package org.openaerospace.registry.web;

import org.openaerospace.registry.domain.PageResponse;
import org.openaerospace.registry.domain.RepositoryRecord;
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

    public RegistryController(RegistryService service) {
        this.service = service;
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
            @RequestParam(defaultValue = "pushed") String sort,
            @RequestParam(defaultValue = "desc") String dir,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "25") int size) {
        return service.search(q, language, license, ageUnit, sort, dir, page, size);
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
