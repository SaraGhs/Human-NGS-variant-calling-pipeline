# Human NGS Variant Calling Workflow

An educational bioinformatics portfolio project documenting work with public NA12878/HG001 sequencing data: read QC, trimming, reference alignment, exploratory small-variant calling and regional GIAB benchmarking. It comprises a small raw-FASTQ workflow and a separate high-coverage CRAM regional analysis; the regional results are not downstream products of the small FASTQ subset.

## Current evidence status

**Original run outputs and reference-check records are no longer available**, as confirmed by the project owner on 1 December 2026. Existing reports and the final benchmark table preserve historical reported results. They cannot currently be independently traced back to the original hap.py outputs, confidence BEDs, alignment/trimming logs or reference-check records.

The repository remains a portfolio record of the workflow and code. It does not establish independently reproduced benchmark performance, a complete clean-run reproduction, genome-wide accuracy or clinical validity. Historical reports with "verified" or "reviewed" in their names must be read with the evidence update at their top.

## Tools and scope

FastQC, MultiQC, Trimmomatic, BWA-MEM, SAMtools, GATK HaplotypeCaller, BCFtools, Python and hap.py are documented in the workflow. Public sources and the remaining provenance gaps are listed in [Reproducibility and data](docs/final/REPRODUCIBILITY_AND_DATA.md).

- Small FASTQ workflow: sequencing QC, paired-read validation, trimming, alignment and exploratory low-depth chromosome 19 calls.
- Separate high-coverage workflow: two selected chromosome 20 regions from the same biological sample, with historical GIAB comparison summaries.
- Python utilities: synthetic unit tests for parsing, pair validation and reporting. These tests do not validate actual variant calls or reproduce the sequencing workflow.

## Historical reported results

The retained reports state that 23,848 of 30,000 input read pairs survived as complete pairs and that two regional comparisons reported 21 and 384 truth-side true-positive units, with 7 and 49 unassessed query units. These are historical reported values, not independently reverified measurements. The retained summary reports zero false positives and false negatives in the assessed regions; the source outputs needed to verify those claims are unavailable.

Unassessed units are not confirmed true or false positives. Truth-side and query-side variant units can differ. The two regional analyses use one sample and do not demonstrate independent biological replication or genome-wide performance. No headline "100% accuracy" claim is made.

## Tests

The public snapshot reviewed on 1 December was missing `scripts/03_summarize_variants.py`, which caused test-module import failure. The original script was recovered unchanged from the owner's local starter archive and is restored in this update. All **13 synthetic unit tests passed** in the local review copy after restoration.

From the repository root:

```bash
python -m unittest discover -s tests -v
```

This is a utility-test result, not an end-to-end NGS or GIAB validation result.

## Reproduction limits

`environment.yml` is an unpinned tool list; the separate hap.py environment and exact historical run commands are not fully recorded. The original full-reference source/hash remains unresolved. Existing scripts assume local inputs, and some historical paths require adaptation. Finalization scripts summarize local benchmark files rather than run the complete variant-calling/benchmark workflow. A fresh independent reproduction requires reconstructing these inputs and commands; the repository is not advertised as a one-command reproducible pipeline.

A new run may be undertaken later to produce new evidence with exact versions, commands and input/output hashes. It would be documented as a new execution, not retroactive verification of missing historical outputs. No new sequencing run was performed in this publication update.

## Documentation

- [Historical scientific report](docs/final/FINAL_SCIENTIFIC_REPORT.md)
- [Retained benchmark table and its evidence status](docs/final/BENCHMARK_METRICS_STATUS.md)
- [Reproducibility and data](docs/final/REPRODUCIBILITY_AND_DATA.md)
- [Publication review](docs/review/PUBLICATION_AUDIT.md)
- [Contribution and attribution](PERSONAL_CONTRIBUTION.md)

The original numbers remain unchanged for transparency. Source sequencing files and model-independent genetic findings are not being regenerated or clinically interpreted here.
