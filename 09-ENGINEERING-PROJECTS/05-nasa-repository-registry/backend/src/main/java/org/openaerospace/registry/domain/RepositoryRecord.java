package org.openaerospace.registry.domain;

import java.time.LocalDateTime;

/**
 * One row of nasa_github_repositories.
 *
 * Field names are camelCase in Java and serialised as snake_case (see
 * spring.jackson.property-naming-strategy), so the JSON vocabulary matches the
 * column names in Access and the CSV export exactly.
 */
public record RepositoryRecord(
        int repoId,
        String fullName,
        String repoName,
        String owner,
        String language,
        String license,
        int ageValue,
        String ageUnit,
        boolean isPublic,
        String url,
        String description,
        LocalDateTime lastPushed,
        LocalDateTime capturedOn
) {
}
