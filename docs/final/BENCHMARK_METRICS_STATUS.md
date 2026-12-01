# Retained Benchmark Table: Evidence Status

[BENCHMARK_METRICS.tsv](BENCHMARK_METRICS.tsv) is an unchanged historical derived table. Original hap.py summaries, logs and confidence-mask records are no longer available. Precision/recall/F1 values and zero FP/FN entries are therefore reported historical results, not independently reverified performance.

The review checked arithmetic only: 21 + 384 = 405 truth-side TP units; 7 + 49 = 56 unassessed query units. Unassessed units are neither verified true nor false positives. The table lacks QUERY.TP and cannot independently establish query precision denominators. The intervals use one sample and do not support genome-wide accuracy claims.
