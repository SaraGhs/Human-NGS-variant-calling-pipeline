# NGS repository publication review

Review date: 1 December 2026.
Repository: https://github.com/SaraGhs/Human-NGS-variant-calling-pipeline

## Verified in this review

The public repository contains preprocessing/alignment scripts, reporting scripts, written regional benchmark reports and a four-row final benchmark table. Table arithmetic yields 405 truth-side true-positive units (21 + 384), zero reported false negatives and false positives, and 56 unassessed query units (7 + 49). These arithmetic checks do not independently verify the underlying hap.py run.

An unchanged public snapshot failed unit-test discovery because tests/test_report_variants.py imports the absent scripts/03_summarize_variants.py. The exact missing source was recovered from Sara's local human-ngs-variant-calling-pipeline-starter.zip. With that file restored in the review copy, all 13 synthetic unit tests passed. These tests validate utilities on synthetic examples, not the real sequencing analysis or the complete workflow.

## Evidence still needed

1. Original hap.py ALL-row summaries for both regions:
   - results/benchmark/NA12878_chr20_happy.summary.csv
   - results/benchmark/NA12878_chr20_validation_happy.summary.csv
2. The corresponding confidence BED files:
   - results/benchmark/chr20_giab_confident.bed
   - results/benchmark/chr20_independent_confident.bed
3. Reference source/accession and checksum records, e.g. docs/reference_check.tsv, plus the record supporting the reported chr20 MD5 match. Matching two contig lengths does not establish complete-reference provenance. The repository itself explicitly leaves full-reference provenance pending.
4. Exact variant-calling and hap.py commands/logs and both environment/version records. environment.yml is an unpinned tool list and does not define the separate hap.py environment. Current finalization scripts summarize existing outputs; they do not themselves reproduce variant calling/benchmark execution.
5. For independent verification of preprocessing/alignment claims: small trimming logs/count summaries and original SAMtools flagstat output. These are preferable to resubmitting large sequencing files.

## Scope and documentation

Preserve the distinction between the small raw-FASTQ workflow and the separate high-coverage CRAM regional analysis. Do not describe the high-coverage benchmark as the downstream result of the 30,000-pair toy FASTQ subset. The two intervals use the same sample; they are not independent biological replicates.

Do not claim genome-wide 100% accuracy, validated variant quality filtering or clinical utility. Unassessed query units are not verified positives or negatives. Truth-side and query-side units can differ; the final TSV lacks QUERY.TP, so it cannot independently establish the precision denominator. Keep the original hap.py metrics and source summaries.

Historical stage reports contain pending-next-stage language that was later superseded. The final report also contains replacement characters in punctuation (e.g. depth range 1-2); fix document encoding when revising the final package. A current README should link a clear execution sequence and distinguish documented results from independently reverified evidence.

## Included update

Only the recovered original scripts/03_summarize_variants.py and this review note are added. No scientific result, benchmark score, original dataset or analysis command is changed. This does not mark the scientific reproducibility audit complete.
