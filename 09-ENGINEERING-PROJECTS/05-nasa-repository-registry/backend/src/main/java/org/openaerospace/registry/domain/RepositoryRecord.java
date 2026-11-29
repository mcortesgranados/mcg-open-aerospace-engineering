package org.openaerospace.registry.domain;

import java.time.LocalDate;
import java.time.LocalDateTime;

/**
 * One row of nasa_github_repositories.
 *
 * Field names are camelCase in Java and serialised as snake_case (see
 * spring.jackson.property-naming-strategy), so the JSON vocabulary matches the
 * column names in Access and the CSV export exactly.
 *
 * The contribution_* fields answer a different question from the rest of the
 * row: not "what is this repository" but "can an outsider act on it".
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
        LocalDateTime capturedOn,
        boolean hasContributing,
        boolean hasCodeOfConduct,
        boolean hasGovernance,
        String guideSource,
        boolean issuesEnabled,
        int contributionScore,
        String contributionStatus,
        LocalDate contributionChecked
) {
}
