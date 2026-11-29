package org.openaerospace.registry.service;

import org.openaerospace.registry.domain.RepositoryRecord;

import java.time.Duration;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * "How long ago was each repository modified" — the analysis the registry exists
 * for, expressed as ten ordered bins.
 *
 * Kept out of AnalyticsService because the bin edges are the specification: if
 * someone argues that 6 hours should not be the first split, this is the file to
 * change, and the chart, the table and the API stay in sync through it.
 */
final class ElapsedTimeAnalytics {

    /** label, upper bound in hours (exclusive). Last entry is unbounded. */
    private static final Object[][] BINS = {
            {"< 1 hour",        1.0},
            {"1-6 hours",       6.0},
            {"6-24 hours",      24.0},
            {"1-3 days",        72.0},
            {"3-7 days",        168.0},
            {"1-4 weeks",       672.0},
            {"1-6 months",      4380.0},
            {"6-12 months",     8760.0},
            {"1-3 years",       26280.0},
            {"> 3 years",       Double.MAX_VALUE},
    };

    private ElapsedTimeAnalytics() {
    }

    /**
     * @return one entry per bin with count, share, cumulative share and the
     *         number of repositories in that bin that carry a license label.
     *         Cumulative is "at most this old", so bin 1 is the youngest.
     */
    static List<Map<String, Object>> bins(List<RepositoryRecord> rows, LocalDateTime reference) {
        long[] count = new long[BINS.length];
        long[] licensed = new long[BINS.length];
        int withDate = 0;

        for (RepositoryRecord r : rows) {
            if (r.lastPushed() == null) {
                continue;
            }
            withDate++;
            double hours = Duration.between(r.lastPushed(), reference).toMinutes() / 60.0;
            int idx = binIndex(hours);
            count[idx]++;
            if (!"Not specified".equals(r.license())) {
                licensed[idx]++;
            }
        }

        List<Map<String, Object>> out = new ArrayList<>();
        long running = 0;
        for (int i = 0; i < BINS.length; i++) {
            running += count[i];
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("label", BINS[i][0]);
            item.put("count", count[i]);
            item.put("pct", pct(count[i], withDate));
            item.put("cumulative_pct", pct(running, withDate));
            item.put("licensed", licensed[i]);
            item.put("median_marker", false);
            out.add(item);
        }
        markMedian(out, withDate);
        return out;
    }

    /** Flags the bin containing the 50th percentile so the chart can highlight it. */
    private static void markMedian(List<Map<String, Object>> bins, int total) {
        if (total == 0) {
            return;
        }
        for (Map<String, Object> bin : bins) {
            if ((double) bin.get("cumulative_pct") >= 50.0) {
                bin.put("median_marker", true);
                return;
            }
        }
    }

    static int binIndex(double hours) {
        for (int i = 0; i < BINS.length; i++) {
            if (hours < (double) BINS[i][1]) {
                return i;
            }
        }
        return BINS.length - 1;
    }

    static List<String> labels() {
        List<String> out = new ArrayList<>();
        for (Object[] bin : BINS) {
            out.add((String) bin[0]);
        }
        return out;
    }

    private static double pct(long part, long total) {
        return total == 0 ? 0 : Math.round(part * 1000.0 / total) / 10.0;
    }
}
