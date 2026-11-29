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
        out.put("elapsed_bins", ElapsedTimeAnalytics.bins(rows, reference));
        out.put("by_year", byYear(rows));
        out.put("heatmap", heatmap(rows));
        out.put("age_curve", ageCurve(rows, reference));
        out.put("language_by_bucket", languageByBucket(rows, reference));
        out.put("language_stats", languageStats(rows, reference));
        out.put("desc_length", descLength(rows));
        out.put("coverage_funnel", coverageFunnel(rows));
        out.put("by_contribution_status", counts(rows, RepositoryRecord::contributionStatus, Integer.MAX_VALUE));
        out.put("contribution_signals", contributionSignals(rows));
        out.put("contribution_by_bucket", contributionByBucket(rows, reference));
        out.put("contribution_by_language", contributionByLanguage(rows));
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

    /** Repositories per calendar year of last push, oldest first. */
    private List<Map<String, Object>> byYear(List<RepositoryRecord> rows) {
        Map<Integer, Long> byYear = new TreeMap<>();
        rows.stream()
                .map(RepositoryRecord::lastPushed)
                .filter(java.util.Objects::nonNull)
                .forEach(p -> byYear.merge(p.getYear(), 1L, Long::sum));

        List<Map<String, Object>> out = new ArrayList<>();
        byYear.forEach((y, c) -> out.add(pair(String.valueOf(y), c)));
        return out;
    }

    /** Push counts as year x month grid for a calendar heatmap. */
    private Map<String, Object> heatmap(List<RepositoryRecord> rows) {
        Map<Integer, long[]> grid = new TreeMap<>();
        rows.stream()
                .map(RepositoryRecord::lastPushed)
                .filter(java.util.Objects::nonNull)
                .forEach(p -> grid.computeIfAbsent(p.getYear(), y -> new long[12])[p.getMonthValue() - 1]++);

        List<String> years = new ArrayList<>();
        List<List<Integer>> data = new ArrayList<>();
        int rowIndex = 0;
        for (Map.Entry<Integer, long[]> e : grid.entrySet()) {
            years.add(String.valueOf(e.getKey()));
            for (int m = 0; m < 12; m++) {
                data.add(List.of(m, rowIndex, (int) e.getValue()[m]));
            }
            rowIndex++;
        }

        Map<String, Object> out = new LinkedHashMap<>();
        out.put("years", years);
        out.put("months", List.of("Jan", "Feb", "Mar", "Apr", "May", "Jun",
                                  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"));
        out.put("data", data);
        return out;
    }

    /** Share of repositories no older than a given number of days. */
    private List<Map<String, Object>> ageCurve(List<RepositoryRecord> rows, LocalDateTime reference) {
        double[] ages = rows.stream()
                .map(RepositoryRecord::lastPushed)
                .filter(java.util.Objects::nonNull)
                .mapToDouble(p -> Duration.between(p, reference).toMinutes() / 1440.0)
                .sorted()
                .toArray();

        int[] thresholds = {0, 1, 2, 3, 7, 14, 21, 30, 60, 90, 180, 270, 365, 548, 730, 1095, 1460, 1825, 2555, 3650};
        List<Map<String, Object>> out = new ArrayList<>();
        for (int t : thresholds) {
            long atMost = 0;
            for (double a : ages) {
                if (a <= t) {
                    atMost++;
                } else {
                    break;
                }
            }
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("days", t);
            item.put("pct", pct(atMost, ages.length));
            out.add(item);
        }
        return out;
    }

    /** Elapsed-time bin x top languages, for a stacked bar. */
    private List<Map<String, Object>> languageByBucket(List<RepositoryRecord> rows, LocalDateTime reference) {
        List<String> top = counts(rows, RepositoryRecord::language, 7).stream()
                .map(m -> String.valueOf(m.get("label")))
                .filter(l -> !"Not specified".equals(l))
                .limit(6)
                .toList();

        long[][] grid = new long[10][top.size()];
        long[] other = new long[10];
        for (RepositoryRecord r : rows) {
            int bucket = r.lastPushed() == null ? 9
                    : ElapsedTimeAnalytics.binIndex(Duration.between(r.lastPushed(), reference).toMinutes() / 60.0);
            int idx = top.indexOf(r.language());
            if (idx >= 0) {
                grid[bucket][idx]++;
            } else {
                other[bucket]++;
            }
        }

        List<String> labels = ElapsedTimeAnalytics.labels();
        List<Map<String, Object>> out = new ArrayList<>();
        for (int b = 0; b < labels.size(); b++) {
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("label", labels.get(b));
            for (int l = 0; l < top.size(); l++) {
                item.put(top.get(l), grid[b][l]);
            }
            item.put("Other", other[b]);
            out.add(item);
        }
        return out;
    }

    /** Per-language count, mean age and license coverage for the top 10 languages. */
    private List<Map<String, Object>> languageStats(List<RepositoryRecord> rows, LocalDateTime reference) {
        return rows.stream()
                .filter(r -> !"Not specified".equals(r.language()))
                .collect(Collectors.groupingBy(RepositoryRecord::language))
                .entrySet().stream()
                .filter(e -> e.getValue().size() >= 5)
                .sorted((a, b) -> Integer.compare(b.getValue().size(), a.getValue().size()))
                .limit(10)
                .map(e -> {
                    List<RepositoryRecord> group = e.getValue();
                    double meanDays = group.stream()
                            .map(RepositoryRecord::lastPushed)
                            .filter(java.util.Objects::nonNull)
                            .mapToDouble(p -> Duration.between(p, reference).toMinutes() / 1440.0)
                            .average().orElse(0);
                    long licensed = group.stream()
                            .filter(r -> !"Not specified".equals(r.license())).count();
                    Map<String, Object> item = new LinkedHashMap<>();
                    item.put("label", e.getKey());
                    item.put("count", group.size());
                    item.put("mean_days", Math.round(meanDays));
                    item.put("licensed", licensed);
                    item.put("licensed_pct", pct(licensed, group.size()));
                    return item;
                })
                .toList();
    }

    /** Description length distribution; 0 means the description is empty. */
    private List<Map<String, Object>> descLength(List<RepositoryRecord> rows) {
        String[] labels = {"empty", "1-50", "51-100", "101-200", "201-400", "> 400"};
        long[] counts = new long[labels.length];
        for (RepositoryRecord r : rows) {
            int len = r.description() == null ? 0 : r.description().trim().length();
            if (len == 0) counts[0]++;
            else if (len <= 50) counts[1]++;
            else if (len <= 100) counts[2]++;
            else if (len <= 200) counts[3]++;
            else if (len <= 400) counts[4]++;
            else counts[5]++;
        }
        List<Map<String, Object>> out = new ArrayList<>();
        for (int i = 0; i < labels.length; i++) {
            out.add(pair(labels[i], counts[i]));
        }
        return out;
    }

    /** total -> has language -> has license -> has both. */
    private List<Map<String, Object>> coverageFunnel(List<RepositoryRecord> rows) {
        long total = rows.size();
        long lang = rows.stream().filter(r -> !"Not specified".equals(r.language())).count();
        long lic = rows.stream().filter(r -> !"Not specified".equals(r.license())).count();
        long both = rows.stream()
                .filter(r -> !"Not specified".equals(r.language()) && !"Not specified".equals(r.license()))
                .count();

        List<Map<String, Object>> out = new ArrayList<>();
        out.add(pair("All repositories", total));
        out.add(pair("Has language", lang));
        out.add(pair("Has license", lic));
        out.add(pair("Has both", both));
        return out;
    }
    /**
     * Contribution status crossed with language.
     *
     * Ten top languages are too many for a table beside three extra columns, so the
     * top eight carry their own column and everything else folds into "Other";
     * "Not specified" stays separate because it is a metadata gap, not a language.
     */
    private Map<String, Object> contributionByLanguage(List<RepositoryRecord> rows) {
        List<String> top = counts(rows, RepositoryRecord::language, 30).stream()
                .map(m -> String.valueOf(m.get("label")))
                .filter(l -> !"Not specified".equals(l))
                .limit(8)
                .toList();

        List<String> statuses = List.of("open", "documented", "silent", "gated", "closed", "unscanned");
        List<Map<String, Object>> out = new ArrayList<>();

        for (String status : statuses) {
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("label", status);
            long total = 0;
            for (String lang : top) {
                item.put(lang, 0L);
            }
            item.put("Not specified", 0L);
            item.put("Other", 0L);

            for (RepositoryRecord r : rows) {
                if (!status.equals(r.contributionStatus())) {
                    continue;
                }
                total++;
                String lang = r.language();
                if (top.contains(lang)) {
                    item.put(lang, ((Number) item.get(lang)).longValue() + 1);
                } else if ("Not specified".equals(lang)) {
                    item.put("Not specified", ((Number) item.get("Not specified")).longValue() + 1);
                } else {
                    item.put("Other", ((Number) item.get("Other")).longValue() + 1);
                }
            }
            item.put("total", total);
            out.add(item);
        }

        List<String> columns = new ArrayList<>(top);
        columns.add("Not specified");
        columns.add("Other");

        Map<String, Object> payload = new LinkedHashMap<>();
        payload.put("languages", columns);
        payload.put("rows", out);
        return payload;
    }
    /** How many repositories publish each element of the contract. */
    private List<Map<String, Object>> contributionSignals(List<RepositoryRecord> rows) {
        List<Map<String, Object>> out = new ArrayList<>();
        out.add(pair("CONTRIBUTING.md", rows.stream().filter(RepositoryRecord::hasContributing).count()));
        out.add(pair("CODE_OF_CONDUCT.md", rows.stream().filter(RepositoryRecord::hasCodeOfConduct).count()));
        out.add(pair("GOVERNANCE.md", rows.stream().filter(RepositoryRecord::hasGovernance).count()));
        out.add(pair("Issues enabled", rows.stream().filter(RepositoryRecord::issuesEnabled).count()));
        return out;
    }

    /** Contribution status crossed with the elapsed-time bins. */
    private List<Map<String, Object>> contributionByBucket(List<RepositoryRecord> rows, LocalDateTime reference) {
        List<String> statuses = List.of("open", "documented", "silent", "gated", "closed");
        String[] labels = {"< 1 hour", "1-6 hours", "6-24 hours", "1-3 days", "3-7 days",
                           "1-4 weeks", "1-6 months", "6-12 months", "1-3 years", "> 3 years"};
        List<Map<String, Object>> out = new ArrayList<>();
        for (int b = 0; b < labels.length; b++) {
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("label", labels[b]);
            for (String s : statuses) {
                item.put(s, 0L);
            }
            out.add(item);
        }

        for (RepositoryRecord r : rows) {
            int bucket = r.lastPushed() == null ? labels.length - 1
                    : ElapsedTimeAnalytics.binIndex(Duration.between(r.lastPushed(), reference).toMinutes() / 60.0);
            String status = r.contributionStatus() == null ? "" : r.contributionStatus();
            if (statuses.contains(status)) {
                Map<String, Object> item = out.get(bucket);
                item.put(status, ((Number) item.get(status)).longValue() + 1);
            }
        }
        return out;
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
