package org.openaerospace.registry.service;

import org.openaerospace.registry.domain.RepositoryRecord;
import org.openaerospace.registry.repository.RegistryRepository;
import org.springframework.stereotype.Service;

import java.time.Duration;
import java.time.LocalDateTime;
import java.time.YearMonth;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

/**
 * Consolidated aggregates for the statistics view.
 *
 * The whole table is read once and aggregated in memory rather than through a
 * dozen SQL GROUP BYs: 636 rows cost nothing, Access SQL has no COUNT DISTINCT,
 * and the bucket arithmetic stays testable Java instead of an IIf() pyramid.
 *
 * Ages are measured from last_pushed to captured_on - the snapshot instant -
 * not to "now", so a chart does not drift as the process keeps running.
 */
@Service
public class AnalyticsService {

    /** Ordered buckets; the label is what the chart axis shows. */
    private static final List<String> BUCKETS =
            List.of("< 1 day", "1-7 days", "8-30 days", "31-90 days", "91-365 days", "> 1 year");

    private static final DateTimeFormatter MONTH = DateTimeFormatter.ofPattern("yyyy-MM");

    private final RegistryRepository repository;

    public AnalyticsService(RegistryRepository repository) {
        this.repository = repository;
    }

    public Map<String, Object> analytics() {
        List<RepositoryRecord> rows = repository.findAll();
        LocalDateTime reference = rows.stream()
                .map(RepositoryRecord::capturedOn)
                .filter(java.util.Objects::nonNull)
                .max(LocalDateTime::compareTo)
                .orElse(LocalDateTime.now());

        Map<String, Object> out = new LinkedHashMap<>();
        out.put("reference_time", reference.toString());
        out.put("totals", totals(rows, reference));
        out.put("by_language", counts(rows, RepositoryRecord::language, Integer.MAX_VALUE));
        out.put("by_license", counts(rows, RepositoryRecord::license, Integer.MAX_VALUE));
        out.put("by_age_unit", counts(rows, RepositoryRecord::ageUnit, Integer.MAX_VALUE));
        out.put("age_buckets", ageBuckets(rows, reference));
        out.put("pushes_by_month", pushesByMonth(rows, reference));
        out.put("recent", extremes(rows, reference, true));
        out.put("oldest", extremes(rows, reference, false));
        out.put("mean_age_days_by_language", meanAgeByLanguage(rows, reference));
        out.put("license_by_age_bucket", licenseByBucket(rows, reference));
        return out;
    }

    private Map<String, Object> totals(List<RepositoryRecord> rows, LocalDateTime reference) {
        long withLicense = rows.stream().filter(r -> !"Not specified".equals(r.license())).count();
        long withLanguage = rows.stream().filter(r -> !"Not specified".equals(r.language())).count();
        long isPublic = rows.stream().filter(RepositoryRecord::isPublic).count();
        double meanDays = rows.stream()
                .map(r -> r.lastPushed())
                .filter(java.util.Objects::nonNull)
                .mapToDouble(p -> Duration.between(p, reference).toMinutes() / 1440.0)
                .average().orElse(0);

        Map<String, Object> t = new LinkedHashMap<>();
        t.put("repositories", rows.size());
        t.put("with_license", withLicense);
        t.put("with_language", withLanguage);
        t.put("public_count", isPublic);
        t.put("license_coverage_pct", pct(withLicense, rows.size()));
        t.put("language_coverage_pct", pct(withLanguage, rows.size()));
        t.put("mean_age_days", Math.round(meanDays * 10) / 10.0);
        return t;
    }

    private List<Map<String, Object>> counts(List<RepositoryRecord> rows,
                                             java.util.function.Function<RepositoryRecord, String> key,
                                             int limit) {
        return rows.stream()
                .collect(Collectors.groupingBy(key, Collectors.counting()))
                .entrySet().stream()
                .sorted(Map.Entry.<String, Long>comparingByValue().reversed()
                        .thenComparing(Map.Entry.comparingByKey()))
                .limit(limit)
                .map(e -> pair(e.getKey(), e.getValue()))
                .toList();
    }

    private List<Map<String, Object>> ageBuckets(List<RepositoryRecord> rows, LocalDateTime reference) {
        long[] counts = new long[BUCKETS.size()];
        for (RepositoryRecord r : rows) {
            counts[bucketIndex(r, reference)]++;
        }
        List<Map<String, Object>> out = new ArrayList<>();
        for (int i = 0; i < BUCKETS.size(); i++) {
            out.add(pair(BUCKETS.get(i), counts[i]));
        }
        return out;
    }

    private List<Map<String, Object>> licenseByBucket(List<RepositoryRecord> rows, LocalDateTime reference) {
        long[][] counts = new long[BUCKETS.size()][2];   // [licensed, unlicensed]
        for (RepositoryRecord r : rows) {
            int idx = bucketIndex(r, reference);
            counts[idx]["Not specified".equals(r.license()) ? 1 : 0]++;
        }
        List<Map<String, Object>> out = new ArrayList<>();
        for (int i = 0; i < BUCKETS.size(); i++) {
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("label", BUCKETS.get(i));
            item.put("licensed", counts[i][0]);
            item.put("unlicensed", counts[i][1]);
            out.add(item);
        }
        return out;
    }

    /** Last 24 months, zero-filled so the line has no gaps. */
    private List<Map<String, Object>> pushesByMonth(List<RepositoryRecord> rows, LocalDateTime reference) {
        Map<YearMonth, Long> byMonth = new TreeMap<>();
        YearMonth end = YearMonth.from(reference);
        for (int i = 23; i >= 0; i--) {
            byMonth.put(end.minusMonths(i), 0L);
        }
        rows.stream()
                .map(RepositoryRecord::lastPushed)
                .filter(java.util.Objects::nonNull)
                .map(YearMonth::from)
                .filter(byMonth::containsKey)
                .forEach(m -> byMonth.merge(m, 1L, Long::sum));

        List<Map<String, Object>> out = new ArrayList<>();
        byMonth.forEach((m, c) -> out.add(pair(m.format(MONTH), c)));
        return out;
    }

    private List<Map<String, Object>> extremes(List<RepositoryRecord> rows, LocalDateTime reference, boolean newest) {
        Comparator<RepositoryRecord> byDate = Comparator.comparing(RepositoryRecord::lastPushed);
        List<RepositoryRecord> sorted = rows.stream()
                .filter(r -> r.lastPushed() != null)
                .sorted(newest ? byDate.reversed() : byDate)
                .limit(12)
                .toList();

        List<Map<String, Object>> out = new ArrayList<>();
        for (RepositoryRecord r : sorted) {
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("label", r.repoName());
            item.put("days", Duration.between(r.lastPushed(), reference).toMinutes() / 1440.0);
            item.put("language", r.language());
            item.put("license", r.license());
            out.add(item);
        }
        return out;
    }

    private List<Map<String, Object>> meanAgeByLanguage(List<RepositoryRecord> rows, LocalDateTime reference) {
        Map<String, List<Double>> byLang = rows.stream()
                .filter(r -> r.lastPushed() != null)
                .collect(Collectors.groupingBy(RepositoryRecord::language,
                        Collectors.mapping(
                                r -> Duration.between(r.lastPushed(), reference).toMinutes() / 1440.0,
                                Collectors.toList())));

        return byLang.entrySet().stream()
                .filter(e -> e.getValue().size() >= 5)              // skip one-off languages
                .sorted(Comparator.comparingDouble((Map.Entry<String, List<Double>> e) -> mean(e.getValue())))
                .limit(12)
                .map(e -> {
                    Map<String, Object> item = new LinkedHashMap<>();
                    item.put("label", e.getKey());
                    item.put("mean_days", Math.round(mean(e.getValue()) * 10) / 10.0);
                    item.put("count", e.getValue().size());
                    return item;
                })
                .toList();
    }

    private static double mean(List<Double> values) {
        return values.stream().mapToDouble(Double::doubleValue).average().orElse(0);
    }

    private static int bucketIndex(RepositoryRecord r, LocalDateTime reference) {
        if (r.lastPushed() == null) {
            return BUCKETS.size() - 1;
        }
        double days = Duration.between(r.lastPushed(), reference).toMinutes() / 1440.0;
        if (days < 1) return 0;
        if (days < 7) return 1;
        if (days < 30) return 2;
        if (days < 90) return 3;
        if (days < 365) return 4;
        return 5;
    }

    private static Map<String, Object> pair(String label, long count) {
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("label", label);
        m.put("count", count);
        return m;
    }

    private static double pct(long part, long total) {
        return total == 0 ? 0 : Math.round(part * 1000.0 / total) / 10.0;
    }
}
