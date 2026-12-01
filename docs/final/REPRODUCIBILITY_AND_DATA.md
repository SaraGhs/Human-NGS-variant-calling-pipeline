# Reproducibility and Data Provenance

## Evidence status

The project owner confirmed on 1 December 2026 that the requested historical outputs and reference-check records are no longer available. The repository preserves reports, code and a derived benchmark table, not a complete record of the original execution. Those retained reports are historical evidence of documented work; they do not replace source outputs for independent numerical verification.

## Sources documented in the historical project

- Small FASTQ subset: `s3://gatk-test-data/wgs_fastq/NA12878_20k/`.
- Separate high-coverage NA12878 CRAM: `https://s3.amazonaws.com/1000genomes/1000G_2504_high_coverage/data/ERR3239334/NA12878.final.cram`.
- Truth benchmark: GIAB HG001 v4.2.1, GRCh38, as recorded in the prior reports.

These identifiers are retained provenance references, not a claim that the exact historical download bytes have now been reverified. The original complete-reference source/accession and checksum remain unresolved. The earlier report states that chromosome 20 MD5 compatibility was checked; the supporting original record is unavailable, so this is not independently confirmed in the current audit.

## Unavailable original evidence

- The two original hap.py summary files, detailed comparison outputs and logs.
- The exact confidence BED inputs/overlap records used for those runs.
- The reference-check file and full-reference provenance/checksum record.
- Original trimming/alignment logs and complete historical environment/command records needed for independent reproduction.

A retained final table, SVG or written report is a derived record, not a replacement for these files. The table does not include QUERY.TP, so the precision denominator cannot be independently reconstructed from that table alone. Truth-side and query-side benchmark units must not be treated as interchangeable.

## What the current review verifies

- The retained table's truth-side arithmetic: 405 reported TP units across two intervals, 56 reported unassessed query units, and truth totals equal TP + FN.
- The missing variant-summary utility was restored unchanged from the original local starter archive.
- All 13 synthetic utility tests passed in the review copy after restoration.

No original sequencing, alignment, variant-calling or hap.py run was independently repeated or numerically reverified. Passing synthetic tests does not establish the historical benchmark scores.

## Environment and future reproduction

`environment.yml` lists unpinned tools. Separate pipeline and hap.py environments were described historically, but a complete pinned pair of environment records is not available. Existing reference preparation accepts a local reference with pending provenance; two contig lengths are only a partial compatibility check.

A future rerun should record exact source identifiers, reference/truth/confidence-mask hashes, tool versions, commands, sample identity and all compact source outputs. It must be presented as a new execution. Until then, this is an evidence-limited workflow portfolio record, not a verified end-to-end reproduction.

## Publication

Keep large FASTQ/BAM/CRAM/reference files out of normal Git uploads. Preserve historical summary values with their evidence label. Do not claim genome-wide 100% accuracy, validated clinical variants or independently established benchmark performance from unavailable source outputs.
