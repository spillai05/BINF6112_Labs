# BINF 6112 Bioinformatics Programming Labs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24669048.svg)](https://doi.org/10.5281/zenodo.24669048)

A collection of 14 programming and bioinformatics lab exercises completed for BINF 6112 / BINF 8112. The repository demonstrates practical programming workflows for working with biological sequence data, genome annotations, genetic variants, protein structures, phylogenetic trees, BLAST results, and gene-expression data.

The exercises progress from shell scripting and basic Python to reusable modules, testing, NumPy-based analysis, pandas data processing, Biopython, and scientific visualization.

**Author:** Shanthi Pillai  
**Repository:** https://github.com/spillai05/BINF6112_Labs

## Repository contents

| Lab | Topic | Main program / files |
|---|---|---|
| [Lab 01](Lab_01/) | FASTA statistics with shell tools | `fasta_stats.sh` |
| [Lab 02](Lab_02/) | FASTQ read quality control | `fastq_qc.py` |
| [Lab 03](Lab_03/) | Counting GFF3 annotation features | `gff_count.py` |
| [Lab 04](Lab_04/) | Summarizing variants in VCF files | `vcf_summary.py` |
| [Lab 05](Lab_05/) | Refactoring and summarizing BED intervals | `bed_summary.py` |
| [Lab 06](Lab_06/) | Filtering and summarizing gene tables | `gene_filter.py` |
| [Lab 07](Lab_07/) | FASTA parsing with a SequenceRecord class | `seqrecord.py` |
| [Lab 08](Lab_08/) | Summarizing protein structures in PDB format | `main.py`, `pdb_tools.py` |
| [Lab 09](Lab_09/) | Newick phylogenetic tree tip counting and tests | `tree_tools.py`, `test_tree.py` |
| [Lab 10](Lab_10/) | Nucleotide composition and GC fraction | `composition.py` |
| [Lab 11](Lab_11/) | Per-column conservation in a PHYLIP alignment | `conservation.py` |
| [Lab 12](Lab_12/) | Filtering BLAST tabular results | `blast_filter.py` |
| [Lab 13](Lab_13/) | GenBank record and Nexus tree summaries | `gb_summary.py` |
| [Lab 14](Lab_14/) | Differential-expression volcano plot | `volcano.py` |

Each lab directory contains its own README with the biological context, input files, execution instructions, and expected output where provided. Sample data and expected-output text files are included in the corresponding lab folders.

## Biological context

The exercises use common bioinformatics formats and analysis tasks:

- **Sequence data:** FASTA and FASTQ files for sequence statistics, read-quality summaries, and nucleotide composition.
- **Genome annotations and variants:** GFF3, BED, and VCF files for feature counting, interval summaries, and variant classification.
- **Protein and structural biology:** PDB files for atom, chain, and residue counts.
- **Evolution and phylogenetics:** Newick and Nexus trees, plus PHYLIP alignments, for counting taxa and measuring sequence conservation.
- **Sequence similarity and gene expression:** BLAST tabular output and expression tables for hit filtering and volcano-plot visualization.

These are small instructional examples intended to demonstrate computational methods. They are not clinical tools or production-grade analysis pipelines.

## Requirements

- Python **3.10 or later**
- Bash for Lab 01 (a Linux or WSL terminal is recommended)
- Git for cloning and version control

The Python standard library is used by several labs. The third-party Python packages required by the scripts in this repository are:

| Package | Used in | Purpose |
|---|---|---|
| NumPy | Labs 10–11 | Array-based nucleotide and alignment calculations |
| pandas | Labs 12 and 14 | Reading and processing tabular data |
| Matplotlib | Lab 14 | Generating the volcano plot |
| Biopython | Lab 13 | Reading GenBank records and Nexus phylogenetic trees |

The package list is maintained in [`requirements.txt`](requirements.txt) and [`environment.yml`](environment.yml).

## Installation

### Option 1: Conda (recommended)

From the repository root, create the environment:

```bash
conda env create -f environment.yml
conda activate binf6112
```

### Option 2: Python virtual environment and pip

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the labs

Clone the repository and move into the lab directory you want to run:

```bash
git clone https://github.com/spillai05/BINF6112_Labs.git
cd BINF6112_Labs
cd Lab_02
python3 fastq_qc.py data/reads.fastq
```

The following commands illustrate how to run the programs from their respective lab directories:

| Lab | Example command |
|---|---|
| 01 | `bash fasta_stats.sh data/sample.fasta` |
| 02 | `python3 fastq_qc.py data/reads.fastq` |
| 03 | `python3 gff_count.py data/annotations.gff3` |
| 04 | `python3 vcf_summary.py data/variants.vcf` |
| 05 | `python3 bed_summary.py data/regions.bed` |
| 06 | `python3 gene_filter.py data/genes.csv` |
| 07 | `python3 seqrecord.py data/sequences.fasta` |
| 08 | `python3 main.py data/structure.pdb` |
| 09 | `python3 test_tree.py` |
| 10 | `python3 composition.py --input data/sequences.fasta` |
| 11 | `python3 conservation.py data/alignment.phy` |
| 12 | `python3 blast_filter.py data/blast.tsv` |
| 13 | `python3 gb_summary.py data/sample.gb data/tree.nex` |
| 14 | `python3 volcano.py data/expression.csv` |

Run each command after changing into its corresponding `Lab_XX` directory. Check that lab's README for input-format details, options, and expected output. Some scripts write output files, such as `best_hits.csv` or `volcano.png`, to the current working directory.

## Testing and expected results

Where supplied, each lab includes an `expected_output.txt` file. Run the program using the sample input described in that lab's README and compare its output with the expected results.

Lab 09 includes unit tests for the Newick tip-counting function. From the `Lab_09` directory, run:

```bash
python3 test_tree.py
```

If pytest is installed, the tests can also be run with:

```bash
python3 -m pytest -q
```

## Reproducibility and FAIR practices

This repository supports reproducibility and reuse by:

- organizing exercises and sample inputs into clearly named lab directories;
- documenting the purpose, input files, commands, and expected results for each exercise;
- listing external Python dependencies in machine-readable environment files;
- tracking changes through Git and GitHub;
- providing citation metadata in `CITATION.cff`;
- archiving a versioned release through Zenodo with a persistent DOI for citation and access.

The archived repository version is available through Zenodo using the DOI below.

## Citation

Please cite this repository and credit the author when referencing or reusing the original work.

**Author:** Shanthi Pillai  
**Repository:** https://github.com/spillai05/BINF6112_Labs  
**DOI:** [10.5281/zenodo.24669048](https://doi.org/10.5281/zenodo.24669048)

GitHub also reads the structured citation information in [`CITATION.cff`](CITATION.cff).

## License and third-party materials

Original code and documentation authored for this repository are licensed under the [MIT License](LICENSE).

Some lab prompts, course slides, sample datasets, and other supplied materials may be owned by the course instructor, institution, or another third party. The MIT License does not override any separate rights or terms that apply to those materials. Check the relevant source and permissions before redistributing them.

## Acknowledgments

These exercises were completed as part of BINF 6112 / BINF 8112 bioinformatics programming coursework. Individual lab folders retain their relevant instructional context and AI-use disclosures where provided.
