# Lab Code Repository

This repository contains my original code and work from programming and bioinformatics labs. It includes Python scripts, Bash/Linux commands, Git exercises, command-line argument handling, and bioinformatics data-processing exercises completed throughout the course.

## Table of Contents

- [Project Overview](#project-overview)
- [Requirements and Dependencies](#requirements-and-dependencies)
- [Installation](#installation)
- [How to Run the Code](#how-to-run-the-code)
- [Example Invocations](#example-invocations)
- [Project Structure](#project-structure)
- [Tests and Examples](#tests-and-examples)
- [Contribution Guidelines](#contribution-guidelines)
- [Versioning](#versioning)
- [Citation](#citation)
- [Accessibility](#accessibility)
- [License](#license)
- [Contact](#contact)

## Project Overview

### What This Project Does

This repository organizes and documents original lab code developed for programming and bioinformatics coursework. The code demonstrates fundamental programming, command-line, version-control, and bioinformatics skills.

### Why This Project Is Useful

The repository provides a centralized, reproducible collection of lab exercises and examples that demonstrate:

- Python programming and scripting
- Bash/Linux command-line tools
- Git and version control
- Command-line arguments using `argparse` and `sys.argv`
- Standard output and error handling using `stdout` and `stderr`
- Biological sequence processing
- Common bioinformatics file formats and data-processing tasks

## Requirements and Dependencies

The repository primarily uses Python's standard library and Bash/Linux command-line tools. No external Python packages are required unless a specific lab states otherwise.

| Requirement / Dependency | Version | Purpose |
|---|---|---|
| Python | 3.10 or later | Running Python scripts |
| Bash | Bash 4+ recommended | Running shell commands and Bash scripts |
| Git | 2.0+ recommended | Version control and repository management |
| `argparse` | Python standard library | Parsing command-line arguments |
| `sys` | Python standard library | Command-line arguments, standard output/error, and exit codes |
| `os` | Python standard library | File and directory operations when used by a lab |
| Linux-compatible terminal | Required for Bash labs | Running command-line exercises |

### Python Dependencies

The Python scripts use modules from the Python standard library where applicable. Standard-library modules do not require separate installation with `pip`.

For example:

```python
import argparse
import sys
```

If an individual lab contains an additional third-party dependency, that dependency should be installed according to the instructions provided in that lab.

## Installation

### 1. Install Python

Install Python 3.10 or later and verify the installation:

```bash
python --version
```

or:

```bash
python3 --version
```

### 2. Install Git

Verify that Git is installed:

```bash
git --version
```

### 3. Clone the Repository

Clone the repository from GitHub:

```bash
git clone <repository-url>
```

Move into the repository:

```bash
cd <repository-directory>
```

### 4. Optional: Create a Python Virtual Environment

A virtual environment can be used to isolate Python dependencies:

```bash
python -m venv .venv
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

No additional packages are required for the standard-library Python scripts in this repository.

## How to Run the Code

Navigate to the directory containing the lab you want to run.

For a Python script without command-line arguments:

```bash
python script.py
```

For a Python script that accepts an input file:

```bash
python script.py --input data.txt
```

For a Bash script:

```bash
bash script.sh
```

For command-line exercises, run the commands from a Bash/Linux-compatible terminal.

The exact input files and command-line arguments vary by lab. Check the relevant lab directory for lab-specific instructions.

## Example Invocations

### Python Script

```bash
python script.py --input example.txt
```

Expected output:

```text
[Expected output for the selected lab]
```

### Bash Script

```bash
bash script.sh
```

Expected output:

```text
[Expected output for the selected lab]
```

These examples demonstrate the general execution format. Individual labs may require different filenames, arguments, or expected outputs.

## Project Structure

```text
.
├── Lab1/
│   └── ...
├── Lab2/
│   └── ...
├── Lab3/
│   └── ...
├── Lab4/
│   └── ...
├── Lab5/
│   └── ...
├── README.md
└── LICENSE
```

Each lab directory contains the code and supporting files associated with that lab.

## Tests and Examples

Where applicable, example input files are provided within the corresponding lab directory.

To test a script:

1. Navigate to the appropriate lab directory.
2. Run the script using the documented command.
3. Compare the program output with the expected output for the exercise.

Example:

```bash
python script.py --input example.txt
```

If a lab includes specific test files or test instructions, those instructions take precedence over the general example above.

## Contribution Guidelines

This repository primarily contains coursework and original lab implementations.

If changes or suggestions are proposed:

- Preserve the existing organization of the repository.
- Clearly describe the purpose of the change.
- Do not remove or modify original work without documenting the change.
- Follow standard Python and Bash formatting conventions.
- Do not commit passwords, API keys, access tokens, or other sensitive information.
- Follow applicable course collaboration and academic-integrity policies.

## Versioning

Repository changes are tracked using Git.

Major milestones may be identified using Git commits and GitHub releases. Version tags may follow the format:

```text
v1.0.0
v1.1.0
v2.0.0
```

The initial archived version of the repository can be identified through its GitHub release and associated DOI when available.

## Citation

If you use or reference this repository, please cite the repository and credit the original author.

**Author:** Shanthi Pillai

**Repository:** `https://github.com/spillai05/BINF6112_Labs`

**DOI:** `<Zenodo DOI, once available>`

A `CITATION.cff` file may also be included in the repository to provide structured citation information.

## Accessibility

This README uses descriptive headings, lists, tables, code blocks, and plain-language instructions to make the repository easier to navigate.

Images added to the repository should include descriptive alternative text where supported. Code examples are provided in copy-and-paste-friendly blocks.

## License

This repository is licensed under the **Non-Commercial Educational License**.

You may view, copy, modify, and use the code for personal, educational, research, and other non-commercial purposes.

Commercial use, including use in a commercial product, service, business, or other revenue-generating activity, requires prior written permission from the author.

If you use or adapt substantial portions of the code, please credit the original author and provide a link to this repository.

See the [LICENSE](LICENSE) file for the complete license terms.

## Contact

**Author:** Shanthi Pillai

**Email:** shanthi.pillai@icloud.com

**GitHub:** spillai05
