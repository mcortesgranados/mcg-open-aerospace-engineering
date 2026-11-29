package org.openaerospace.registry.domain;

import java.util.List;

/** Envelope for a filtered, sorted, paginated slice of the registry. */
public record PageResponse<T>(
        List<T> items,
        int page,
        int size,
        long total,
        int totalPages
) {
    public static <T> PageResponse<T> of(List<T> items, int page, int size, long total) {
        int pages = size <= 0 ? 0 : (int) Math.ceil(total / (double) size);
        return new PageResponse<>(items, page, size, total, pages);
    }
}
