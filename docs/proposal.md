# Proposed explorer

The intended research question is whether a reproducible explorer can connect
ancient protein fragments to transparent peptide-screening evidence. This
repository currently implements only validated sequence input and composition
features. It does not reproduce a published activity model or discovery pipeline.

## Planned inputs

Each future protein record needs an accession, source URL, release/checksum,
organism, reconstruction method and uncertainty annotations. Preserve licensing
and attribution. Do not silently substitute modern sequences for reconstructed
ancient proteins, or resolve ambiguous residues without recording the rule.

A model adapter would need its exact checkpoint, training data, preprocessing,
license, supported sequence lengths and target organisms. Keep training and
held-out homologous families separate where possible. Compare a learned method
with simple composition baselines; publish scores and failure cases per sequence.

## Evaluation needed

Before activity claims, define the target assay and measurement units, freeze a
held-out dataset, and evaluate discrimination/calibration on that task. Sequence
composition alone cannot establish activity, toxicity, novelty or resistance
avoidance. Model predictions also do not replace experimental measurements.

A future interface should show evidence provenance beside a candidate and make
missing evidence visible. Structure prediction and evolutionary visualization
are optional later additions, rather than prerequisites for a valid first test.

## Current example provenance

`examples/toy.fasta` contains two deliberately simple authored strings. The feature
set `AILMFWYV` and charge proxy `(count(KR)-count(DE))/length` are explicit software
definitions, not a fitted predictor. Tests check arithmetic and reject unsupported
residue symbols. There are no trained parameters or claimed biological findings.
