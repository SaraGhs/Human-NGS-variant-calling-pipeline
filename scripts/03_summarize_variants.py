#!/usr/bin/env python3
"""Summarize a single-sample, normalized VCF (research/training use only).

No genetic disease or clinical significance is inferred. Variant summary counts
are based on records, not unique genes or clinically interpreted alleles.
"""
from __future__ import annotations
import argparse
import csv
import gzip
import json
from collections import Counter
from pathlib import Path


def open_vcf(path):
    return gzip.open(path, "rt") if str(path).endswith(".gz") else open(path, "rt", encoding="utf-8")


def classify_variant(ref: str, alt: str) -> str:
    if alt.startswith("<") or "[" in alt or "]" in alt or alt == "*":
        return "other"
    if len(ref) == len(alt) == 1:
        return "SNP"
    if len(ref) < len(alt):
        return "insertion"
    if len(ref) > len(alt):
        return "deletion"
    return "other"


def parse_vcf(path):
    rows = []
    with open_vcf(path) as stream:
        for line in stream:
            if not line.strip() or line.startswith("#"):
                continue
            fields = line.rstrip("\n").split("\t")
            if len(fields) < 8:
                raise ValueError("Invalid VCF record: fewer than 8 columns")
            chrom, pos, _id, ref, alt, qual, status, info = fields[:8]
            info_map = {}
            for item in info.split(";"):
                if "=" in item:
                    k, v = item.split("=", 1)
                    info_map[k] = v
            fmt = fields[8].split(":") if len(fields) > 9 else []
            sample = fields[9].split(":") if len(fields) > 9 else []
            sample_map = dict(zip(fmt, sample))
            depth = info_map.get("DP") or sample_map.get("DP") or ""
            for allele in alt.split(","):
                rows.append({
                    "chrom": chrom, "pos": pos, "ref": ref, "alt": allele,
                    "type": classify_variant(ref, allele),
                    "quality": qual, "filter": status, "depth": depth,
                    "genotype": sample_map.get("GT", ""),
                })
    return rows


def summarize(rows):
    type_counts = Counter(x["type"] for x in rows)
    filter_counts = Counter(x["filter"] for x in rows)
    passing = sum(1 for x in rows if x["filter"] in ("PASS", "."))
    return {
        "total_variant_alleles": len(rows),
        "variant_types": dict(type_counts),
        "filter_status": dict(filter_counts),
        "pass_or_unfiltered": passing,
        "note": "Exploratory single-sample variant calls; not diagnostic. Counts are per ALT allele.",
    }


def write_outputs(rows, outdir, figdir):
    outdir.mkdir(parents=True, exist_ok=True)
    figdir.mkdir(parents=True, exist_ok=True)
    columns = ["chrom", "pos", "ref", "alt", "type", "quality", "filter", "depth", "genotype"]
    with (outdir / "variants_summary.tsv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    summary = summarize(rows)
    (outdir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    labels = ["SNP", "insertion", "deletion", "other"]
    counts = [summary["variant_types"].get(t, 0) for t in labels]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(labels, counts)
    ax.set_ylabel("Number of called ALT alleles")
    ax.set_title("Variant classes in chromosome 19 subset")
    fig.tight_layout()
    fig.savefig(figdir / "variant_types.png", dpi=180)
    plt.close(fig)

    qualities = []
    for r in rows:
        try:
            qualities.append(float(r["quality"]))
        except ValueError:
            continue
    fig, ax = plt.subplots(figsize=(7, 4))
    if qualities:
        ax.hist(qualities, bins=min(30, max(5, len(qualities) // 2)))
    ax.set_xlabel("VCF QUAL")
    ax.set_ylabel("Number of called ALT alleles")
    ax.set_title("Variant quality distribution")
    fig.tight_layout()
    fig.savefig(figdir / "variant_quality.png", dpi=180)
    plt.close(fig)
    return summary


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--vcf", type=Path, required=True)
    p.add_argument("--outdir", type=Path, default=Path("results/reports"))
    p.add_argument("--figdir", type=Path, default=Path("results/figures"))
    args = p.parse_args()
    if not args.vcf.is_file():
        p.error(f"VCF not found: {args.vcf}")
    rows = parse_vcf(args.vcf)
    summary = write_outputs(rows, args.outdir, args.figdir)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
