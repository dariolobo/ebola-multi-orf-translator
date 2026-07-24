# Ebola Virus Multi-ORF Genome Translator & Proteome Extractor

An automated Python bioinformatics pipeline engineered to parse complete viral genomic sequences (Ebola virus) and perform multi-frame open reading frame (ORF) extraction, translation, and peptide reporting.

---

## 🧬 Scientific & Biological Context

Unlike simple single-ORF prokaryotic scripts that only locate the first absolute initiation codon (`ATG`), this pipeline uses an iterative scanning strategy across all three forward reading frames. 

The tool automates the functional annotation workflow by:
1. Ingesting raw genomic sequence files in standard FASTA format (`ebola.fasta`).
2. Scanning forward frames for initiation (`ATG`) and termination triplets (`UAA`, `UAG`, `UGA`).
3. Translating nucleotide triplets into primary amino acid sequences using standard genetic code mapping.
4. Exporting structured peptide records containing sequence lengths, reading frames, and translated protein products.

---

## 🏗️ Repository Architecture

The project is structured into modular utility scripts for clean execution:

```text
ebola.fasta (Genome Input)
     │
     ▼
extractor.py ──► Core functional modules (FASTA parsing, translation logic)
     │
     ▼
  main.py    ──► Pipeline entry point & orchestrator
     │
     ▼
Console Output / Multi-ORF Translation Report
```

### Module Breakdown
* **`main.py`**: Entry-point orchestrator responsible for environment setup, file I/O handling, and pipeline flow.
* **`extractor.py`**: Functional utility core containing sequence processing and translation functions.
* **`ebola.fasta`**: Validated complete genomic sequence dataset of the Ebola virus.

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.8+**
* **Biopython** library

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/dariolobo/ebola-multi-orf-translator.git
   cd ebola-multi-orf-translator
   ```

2. **Create and activate a virtual environment (Recommended):**
   ```bash
   python3 -m venv bio_env
   source bio_env/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install biopython
   ```

---

## 💻 Usage

Run the pipeline from your terminal using `main.py`:

```bash
python3 main.py
```

---

## 📊 Sample Output

When running `python3 main.py`, the console displays a summary and a preview of the extraction, while exporting the full dataset to `ebola_results.txt`:

```text
==================================================
AUTOMATED MULTI-ORF PIPELINE - GITHUB PORTAFOLIO STANDARDS
==================================================
Organism:                >KJ660346.2 Zaire ebolavirus isolate H.sapiens-wt/...
Total Peptides Extracted: 53
==================================================
Preview of the first 5 extracted peptides:
Peptide 1: MRKINNFPLIEIYIGI...
Peptide 2: MDSRPQKVWMTPSLTESDMDYHKILTAGLSVQQGIVRQRVIPVYQVNNLEEIC...
Peptide 3: MSM...
Peptide 4: MG...
Peptide 5: MSKV...
==================================================
SUCCESS: Comprehensive results exported to 'ebola_results.txt'
==================================================
```

> **Note:** The full translation details for all 53 extracted peptides are exported and stored in the automatically generated `ebola_results.txt` file.

---

## 🛠️ Built With

* **[Python 3](https://www.python.org/)** - Core programming language.
* **[Biopython](https://biopython.org/)** - For FASTA sequence parsing and biological data handling.