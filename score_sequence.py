"""Composition features for a proposed peptide explorer, not activity predictions."""

import argparse
import json
from pathlib import Path

AMINO_ACIDS = frozenset("ACDEFGHIKLMNPQRSTVWY")
HYDROPHOBIC = frozenset("AILMFWYV")  # Explicit feature definition, not a learned scale.


def score(sequence):
    sequence = "".join(sequence.split()).upper()
    if not sequence:
        raise ValueError("Sequence is empty")
    unknown = set(sequence) - AMINO_ACIDS
    if unknown:
        raise ValueError(
            f"Only the 20 standard amino-acid letters are supported: {sorted(unknown)}"
        )
    positive = sum(sequence.count(letter) for letter in "KR")
    negative = sum(sequence.count(letter) for letter in "DE")
    return {
        "sequence": sequence,
        "length": len(sequence),
        "positive_residues_KR": positive,
        "negative_residues_DE": negative,
        "charge_density_proxy": (positive - negative) / len(sequence),
        "hydrophobic_fraction_AILMFWYV": sum(letter in HYDROPHOBIC for letter in sequence)
        / len(sequence),
        "method": "composition-v1; histidine, termini, pH and modifications are not modeled",
        "activity_prediction": None,
    }


def read_fasta(path):
    name, pieces = None, []
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        if line.startswith(">"):
            if name is not None:
                yield name, "".join(pieces)
            name, pieces = line[1:].strip(), []
            if not name:
                raise ValueError("FASTA header is empty")
        elif name is None:
            raise ValueError("FASTA sequence precedes its header")
        else:
            pieces.append(line.strip())
    if name is None:
        raise ValueError("FASTA file is empty")
    yield name, "".join(pieces)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--sequence")
    source.add_argument("--fasta", type=Path)
    args = parser.parse_args()
    records = [("input", args.sequence)] if args.sequence is not None else read_fasta(args.fasta)
    print(json.dumps([{"id": name, **score(sequence)} for name, sequence in records], indent=2))


if __name__ == "__main__":
    main()
