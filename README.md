# Molecular De-Extinction Explorer

**Status: research proposal, with one runnable composition example.** The proposed
explorer would connect ancient-proteome provenance, peptide candidates and published
activity models. Proteome mining, learned activity prediction and a web interface
are planned capabilities.

## Try the implemented example

Python 3.10+; no dependencies or model downloads.

```sh
python3 score_sequence.py --fasta examples/toy.fasta
python3 score_sequence.py --sequence KKRRAAAA
python3 -m unittest discover -s tests -v
```

The output reports sequence length, a charge-density proxy and a defined
hydrophobic-residue fraction. These are composition features, **not antimicrobial
activity, safety or efficacy scores**. The charge proxy counts K/R minus D/E;
it omits pH, termini, histidine and modifications.

## Data and limits

The two example sequences were authored for software demonstration. They do not
come from extinct organisms. No biological dataset or trained model is bundled,
and no candidate has been experimentally validated by this project.

[The proposal](docs/proposal.md) describes the intended data and evaluation path.
Published background includes [Maasch et al., 2023](https://pubmed.ncbi.nlm.nih.gov/37516110/)
and [the 2024 APEX study](https://www.nature.com/articles/s41551-024-01201-x);
those studies' results are not results of this repository.
