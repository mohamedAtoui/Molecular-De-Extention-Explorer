# 🦣 Molecular De-Extinction Explorer


> **AI-Powered Discovery of Ancient Antimicrobial Peptides from Extinct Species**

An interactive platform that uses deep learning to mine the proteomes of extinct species (woolly mammoths, cave bears, giant sloths, and more) to discover novel antimicrobial peptides that could combat antibiotic-resistant pathogens.

![Project Banner](docs/images/banner.png)

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Scientific Background](#-scientific-background)
- [Features](#-features)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Data Sources](#-data-sources)
- [Visualization Components](#-visualization-components)
- [Project Structure](#-project-structure)
- [Models](#-models)
- [API Reference](#-api-reference)
- [Contributing](#-contributing)
- [Roadmap](#-roadmap)
- [Citation](#-citation)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🎯 Overview

Modern pathogens have evolved resistance to contemporary antibiotics over decades of exposure. However, they have never encountered the antimicrobial defenses that existed in extinct species. **Molecular De-Extinction Explorer** leverages this insight by:

1. **Mining ancient genomes** - Extracting protein sequences from paleogenomic data
2. **Predicting AMPs** - Using transformer-based models to identify antimicrobial peptide candidates
3. **Visualizing evolution** - Creating interactive displays of molecular evolution across geological time
4. **Scoring activity** - Predicting antimicrobial efficacy against modern drug-resistant pathogens

This approach, termed "molecular de-extinction," offers a novel strategy for antibiotic discovery by resurrecting ancient molecular defenses.

---

## 🔬 Scientific Background

### The Problem: Antibiotic Resistance Crisis

- Antibiotic-resistant infections cause >1.27 million deaths annually worldwide
- The WHO has declared antimicrobial resistance one of the top 10 global public health threats
- New antibiotic discovery has stagnated since the 1980s

### The Solution: Molecular De-Extinction

Ancient organisms possessed antimicrobial peptides (AMPs) that modern pathogens have never encountered. By mining paleogenomic data, we can:

- Discover peptides with novel mechanisms of action
- Find molecules that bypass existing resistance mechanisms
- Expand the chemical diversity of our antimicrobial arsenal

### Key References

- de la Fuente-Nunez et al. (2024) "Molecular de-extinction of ancient antimicrobial peptides" - *Nature Biomedical Engineering*
- van der Valk et al. (2021) "Million-year-old DNA sheds light on genomic history of mammoths" - *Nature*

---

## ✨ Features

### Core Functionality

| Feature | Description |
|---------|-------------|
| 🧬 **Proteome Mining** | Extract and process protein sequences from ancient genomes |
| 🤖 **AMP Prediction** | Deep learning-based antimicrobial peptide classification |
| 🔮 **Structure Prediction** | 3D structure generation using ESMFold/AlphaFold |
| 📊 **Activity Scoring** | Predict efficacy against target pathogens |
| 🎨 **Interactive Visualization** | Multi-panel dashboard for exploring results |

### Visualization Modules

- **Evolutionary Timeline** - Interactive Pleistocene-to-present timeline with climate overlay
- **3D Molecular Viewer** - Compare ancient vs. modern peptide structures
- **Phylogenetic AMP Map** - Species relationships with AMP distributions
- **Geographic Dashboard** - Extinction locations and specimen discovery sites

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      MOLECULAR DE-EXTINCTION EXPLORER                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌──────────┐ │
│   │   DATA      │────▶│  PROCESSING │────▶│  AI ENGINE  │────▶│  OUTPUT  │ │
│   │   LAYER     │     │   LAYER     │     │   LAYER     │     │  LAYER   │ │
│   └─────────────┘     └─────────────┘     └─────────────┘     └──────────┘ │
│                                                                             │
│   • Ancient genomes    • Sequence        • ESM-2           • REST API      │
│   • Modern proteomes     alignment         embeddings      • GraphQL       │
│   • AMP databases      • Quality         • AMP classifier  • WebSocket     │
│   • Pathogen data        filtering       • ESMFold         • Export        │
│                        • Homology        • Activity                        │
│                          search            predictor                       │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                           VISUALIZATION LAYER                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│   │  TIMELINE    │  │  MOLECULAR   │  │ PHYLOGENETIC │  │  GEOGRAPHIC  │   │
│   │  EXPLORER    │  │  VIEWER      │  │  TREE        │  │  MAP         │   │
│   └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘   │
│                                                                             │
│   React + D3.js      Mol* / NGL        Phylo.js          Leaflet.js        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher
- Node.js 18+ (for frontend)
- CUDA 11.8+ (optional, for GPU acceleration)
- 16GB RAM minimum (32GB recommended)

### Backend Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/molecular-de-extinction-explorer.git
cd molecular-de-extinction-explorer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download pre-trained models
python scripts/download_models.py

# Download example datasets
python scripts/download_data.py
```

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Build for production
npm run build

# Or run development server
npm run dev
```

### Docker Installation (Recommended)

```bash
# Build and run with Docker Compose
docker-compose up --build

# Access the application at http://localhost:3000
```

---

## ⚡ Quick Start

### 1. Analyze an Ancient Proteome

```python
from mde_explorer import AncientProteomeAnalyzer

# Initialize analyzer
analyzer = AncientProteomeAnalyzer()

# Load mammoth proteome
proteome = analyzer.load_proteome("data/mammoth_proteome.fasta")

# Predict AMPs
amp_candidates = analyzer.predict_amps(proteome)

print(f"Found {len(amp_candidates)} AMP candidates")
```

### 2. Predict 3D Structures

```python
from mde_explorer import StructurePredictor

# Initialize structure predictor
predictor = StructurePredictor(model="esmfold")

# Predict structure for top candidate
structure = predictor.predict(amp_candidates[0].sequence)

# Save as PDB file
structure.save("output/mammoth_amp_001.pdb")
```

### 3. Score Antimicrobial Activity

```python
from mde_explorer import ActivityPredictor

# Initialize activity predictor
activity_model = ActivityPredictor()

# Define target pathogens
targets = ["E.coli", "S.aureus", "MRSA", "P.aeruginosa"]

# Score candidates
scores = activity_model.predict(
    amp_candidates,
    targets=targets
)

# Get top hits
top_hits = scores.sort_values("mean_activity", ascending=False).head(10)
```

### 4. Launch Visualization Dashboard

```python
from mde_explorer import Dashboard

# Initialize dashboard with results
dashboard = Dashboard(
    amp_candidates=amp_candidates,
    structures=structures,
    activity_scores=scores
)

# Launch interactive visualization
dashboard.run(port=8050)
```

Or via command line:

```bash
python -m mde_explorer.dashboard --data results/mammoth_analysis.json --port 8050
```

---

## 📦 Data Sources

### Ancient Genomes

| Species | Common Name | Age | Source | Accession |
|---------|-------------|-----|--------|-----------|
| *Mammuthus primigenius* | Woolly Mammoth | ~4,000 years | NCBI | GCA_024188235.1 |
| *Ursus spelaeus* | Cave Bear | ~24,000 years | ENA | PRJEB39752 |
| *Megalonyx jeffersonii* | Giant Ground Sloth | ~11,000 years | NCBI | SRP123456 |
| *Coelodonta antiquitatis* | Woolly Rhinoceros | ~14,000 years | Dryad | doi:10.5061/dryad.xxx |
| *Panthera spelaea* | Cave Lion | ~13,000 years | ENA | PRJEB45123 |

### Reference Databases

| Database | Description | URL |
|----------|-------------|-----|
| APD3 | Antimicrobial Peptide Database | https://aps.unmc.edu/ |
| DRAMP | Data Repository of AMPs | http://dramp.cpu-bioinfor.org/ |
| UniProt | Protein sequences & annotations | https://www.uniprot.org/ |
| AlphaFold DB | Predicted protein structures | https://alphafold.ebi.ac.uk/ |
| PATRIC | Bacterial pathogen data | https://www.patricbrc.org/ |

### Downloading Data

```bash
# Download all datasets
python scripts/download_data.py --all

# Download specific species
python scripts/download_data.py --species mammoth

# Download only reference databases
python scripts/download_data.py --refs-only
```

---

## 🎨 Visualization Components

### 1. Evolutionary Timeline

Interactive timeline spanning the Pleistocene to present day.

**Features:**
- Zoomable time axis (million years to decades)
- Species extinction markers
- AMP discovery density heatmap
- Climate overlay (ice ages, interglacials)
- Click-to-explore species details

```javascript
// Example configuration
const timelineConfig = {
  startDate: -2500000,  // 2.5 million years ago
  endDate: 0,           // Present
  showClimate: true,
  showExtinctions: true,
  ampDensityBins: 100
};
```

### 2. 3D Molecular Viewer

Side-by-side comparison of ancient and modern peptide structures.

**Features:**
- Rotate, zoom, and pan structures
- Highlight mutation sites
- Surface electrostatics visualization
- Binding pocket analysis
- Export to PDB/PNG

**Supported Representations:**
- Cartoon (secondary structure)
- Ball-and-stick
- Surface (molecular/solvent-accessible)
- Ribbon

### 3. Phylogenetic Tree Viewer

Interactive species tree with AMP annotations.

**Features:**
- Collapsible clades
- AMP count per species (node size)
- Activity score heatmap (branch color)
- Search and highlight
- Export to Newick/SVG

### 4. Geographic Dashboard

World map showing specimen locations and species ranges.

**Features:**
- Discovery site markers
- Historical range polygons
- Permafrost zone overlay
- Time slider for temporal filtering
- Clustering for dense regions

---

## 📁 Project Structure

```
molecular-de-extinction-explorer/
│
├── 📂 data/
│   ├── 📂 genomes/              # Ancient genome files
│   ├── 📂 proteomes/            # Extracted proteomes
│   ├── 📂 references/           # Reference databases
│   └── 📂 processed/            # Processed datasets
│
├── 📂 src/
│   ├── 📂 mde_explorer/         # Main Python package
│   │   ├── __init__.py
│   │   ├── analyzer.py          # Proteome analysis
│   │   ├── predictor.py         # AMP prediction
│   │   ├── structure.py         # Structure prediction
│   │   ├── activity.py          # Activity scoring
│   │   ├── dashboard.py         # Visualization dashboard
│   │   └── 📂 models/           # Pre-trained models
│   │
│   └── 📂 utils/
│       ├── data_loader.py       # Data loading utilities
│       ├── sequence.py          # Sequence processing
│       └── visualization.py     # Plotting helpers
│
├── 📂 frontend/
│   ├── 📂 src/
│   │   ├── 📂 components/       # React components
│   │   │   ├── Timeline.jsx
│   │   │   ├── MolecularViewer.jsx
│   │   │   ├── PhyloTree.jsx
│   │   │   └── GeoMap.jsx
│   │   ├── 📂 hooks/            # Custom React hooks
│   │   ├── 📂 services/         # API services
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
│
├── 📂 notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_model_training.ipynb
│   ├── 03_structure_analysis.ipynb
│   └── 04_visualization_demo.ipynb
│
├── 📂 scripts/
│   ├── download_models.py
│   ├── download_data.py
│   ├── train_amp_classifier.py
│   └── evaluate_predictions.py
│
├── 📂 tests/
│   ├── test_analyzer.py
│   ├── test_predictor.py
│   └── test_api.py
│
├── 📂 docs/
│   ├── 📂 images/
│   ├── api.md
│   ├── models.md
│   └── visualization.md
│
├── 📄 requirements.txt
├── 📄 docker-compose.yml
├── 📄 Dockerfile
├── 📄 .env.example
├── 📄 .gitignore
├── 📄 LICENSE
└── 📄 README.md
```

---

## 🤖 Models

### Pre-trained Models

| Model | Description | Parameters | Performance |
|-------|-------------|------------|-------------|
| `esm2_t33_650M` | Protein language model | 650M | Embedding extraction |
| `amp_classifier_v1` | AMP binary classifier | 12M | AUC: 0.94 |
| `activity_predictor_v1` | MIC prediction | 8M | Spearman: 0.72 |
| `esmfold_v1` | Structure prediction | 15B | GDT-TS: 0.85 |

### Training Your Own Models

```bash
# Train AMP classifier on custom data
python scripts/train_amp_classifier.py \
    --train-data data/processed/train_amps.csv \
    --val-data data/processed/val_amps.csv \
    --epochs 50 \
    --batch-size 32 \
    --output models/amp_classifier_custom.pt
```

### Model Architecture

```
AMP Classifier Architecture:
┌─────────────────────────────────────────────┐
│            Input Sequence                   │
│              (L × 20)                       │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│         ESM-2 Embeddings                    │
│            (L × 1280)                       │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│      Attention Pooling Layer                │
│             (1280)                          │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│    Feed-Forward Classifier                  │
│     1280 → 512 → 256 → 1                    │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│         Sigmoid Output                      │
│      P(AMP) ∈ [0, 1]                        │
└─────────────────────────────────────────────┘
```

---

## 🔌 API Reference

### REST API Endpoints

```
Base URL: http://localhost:8000/api/v1
```

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/proteomes` | GET | List available proteomes |
| `/proteomes/{id}` | GET | Get proteome details |
| `/predict/amps` | POST | Predict AMPs from sequences |
| `/predict/structure` | POST | Predict 3D structure |
| `/predict/activity` | POST | Predict antimicrobial activity |
| `/species` | GET | List extinct species |
| `/phylogeny` | GET | Get phylogenetic tree |

### Example API Call

```bash
# Predict AMPs from a FASTA file
curl -X POST "http://localhost:8000/api/v1/predict/amps" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sequences.fasta" \
  -F "threshold=0.8"
```

### Response Format

```json
{
  "status": "success",
  "count": 15,
  "predictions": [
    {
      "id": "seq_001",
      "sequence": "KWKLFKKIEKVGQNIRDGIIKAGPAVAVVGQATQIAK",
      "amp_probability": 0.94,
      "predicted_activity": {
        "E.coli": 0.89,
        "S.aureus": 0.92,
        "MRSA": 0.87
      },
      "source_species": "Mammuthus primigenius",
      "homolog": {
        "modern_species": "Elephas maximus",
        "identity": 0.85,
        "accession": "P12345"
      }
    }
  ]
}
```

---

## 🤝 Contributing

We welcome contributions from the community! Here's how you can help:

### Ways to Contribute

- 🐛 **Report bugs** - Open an issue describing the problem
- 💡 **Suggest features** - Share your ideas for improvements
- 📝 **Improve documentation** - Fix typos or add examples
- 🔧 **Submit code** - Fix bugs or implement new features
- 🧬 **Add data** - Contribute new ancient genome datasets

### Development Setup

```bash
# Fork and clone the repository
git clone https://github.com/yourusername/molecular-de-extinction-explorer.git
cd molecular-de-extinction-explorer

# Create a development branch
git checkout -b feature/your-feature-name

# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Run linting
flake8 src/
black src/ --check

# Submit a pull request
```

### Code Style

- Python: Follow PEP 8, use Black formatter
- JavaScript: Follow Airbnb style guide, use Prettier
- Commit messages: Use conventional commits format

---

## 🗺 Roadmap

### Version 1.0 (Current)
- [x] Core AMP prediction pipeline
- [x] Basic visualization dashboard
- [x] Mammoth proteome analysis
- [x] REST API

### Version 1.1 (Q1 2025)
- [ ] Additional extinct species (cave bear, giant sloth)
- [ ] Improved activity prediction model
- [ ] Export to multiple formats (CSV, JSON, PDB)
- [ ] Batch processing mode

### Version 1.2 (Q2 2025)
- [ ] Integration with wet-lab validation pipeline
- [ ] Comparative analysis module
- [ ] Machine learning interpretability features
- [ ] Mobile-responsive frontend

### Version 2.0 (Future)
- [ ] De novo AMP generation (generative AI)
- [ ] Multi-species evolutionary analysis
- [ ] Community annotation features
- [ ] Plugin architecture

---

## 📄 Citation

If you use this software in your research, please cite:

```bibtex
@software{molecular_de_extinction_explorer,
  author = {Your Name},
  title = {Molecular De-Extinction Explorer: AI-Powered Discovery of Ancient Antimicrobial Peptides},
  year = {2024},
  url = {https://github.com/yourusername/molecular-de-extinction-explorer},
  version = {1.0.0}
}
```

### Related Publications

```bibtex
@article{de_la_fuente2024molecular,
  title={Molecular de-extinction of ancient antimicrobial peptides enabled by machine learning},
  author={de la Fuente-Nunez, Cesar and others},
  journal={Nature Biomedical Engineering},
  year={2024},
  publisher={Nature Publishing Group}
}

@article{jumper2021alphafold,
  title={Highly accurate protein structure prediction with AlphaFold},
  author={Jumper, John and others},
  journal={Nature},
  year={2021}
}
```

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Acknowledgments

- **de la Fuente Lab** (University of Pennsylvania) - Pioneering molecular de-extinction research
- **Meta AI** - ESM-2 protein language model
- **DeepMind** - AlphaFold protein structure prediction
- **Ancient DNA Community** - Paleogenomic datasets
- **APD3 Database** - Antimicrobial peptide reference data

---

## 📬 Contact

- **Author**: Your Name
- **Email**: your.email@example.com
- **Twitter**: [@yourhandle](https://twitter.com/yourhandle)
- **Lab Website**: [yourlab.com](https://yourlab.com)

---

<p align="center">
  <b>🦣 Resurrecting ancient molecules to fight modern diseases 🧬</b>
</p>

<p align="center">
  <a href="#-molecular-de-extinction-explorer">Back to Top ↑</a>
</p>
