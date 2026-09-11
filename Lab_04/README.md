# Lab 04 — Summarizing Variants in a VCF (with AI, disclosed)

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Sep 10, 2026 · Mini-Project 04 · in-person, 5:30–6:45 PM**

Variant callers produce VCF files, and you often need a quick summary: how many SNPs versus indels, and how many variants per chromosome. In this lab you may use an AI assistant to help write the parser — but you must **disclose** that use and **validate** the code with a small test, exactly as the course policy requires.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 08: Generative AI in Practice).

## Where this goes

Add a `Lab_04/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_04"`.

## What is in this folder

- `data/variants.vcf` — the VCF file to summarize (header lines start with `#`).
- `vcf_summary.py` — **the template you complete**, including a disclosure block and a self-test.
- `expected_output.txt` — what your finished program should print.
- `Lab_04.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `vcf_summary.py` so that, given a VCF file, it prints the number of **SNPs**, the number of **indels**, and the **variants per chromosome**.

- A variant is a **SNP** when both REF and ALT are a single base; otherwise it is an **indel**.
- Fill in the **AI-use disclosure** comment (or write "No AI used").
- Complete the **`test_classify` self-test** so the code validates itself before running.

Run it from the terminal:

```bash
python3 vcf_summary.py data/variants.vcf
```

Your output should match `expected_output.txt`:

```
SNPs: 3
indels: 2
variants per chromosome:
  chr1	3
  chr2	2
```

## Tips

- VCF header lines start with `#` — skip them. Columns are tab-separated; CHROM is index 0, REF is index 3, ALT is index 4.
- SNP vs indel: compare `len(ref)` and `len(alt)`.
- If you ask an AI for help, paste only this generic problem — never real patient data.
- Run the self-test: if `test_classify()` passes silently, your helper is correct.

## Stretch goals (optional)

- Also count **transitions vs transversions** among the SNPs.
- Report the mean **QUAL** (column 6) of the variants.
- Write the summary to a CSV file as well as printing it.

## How to submit

- Keep your work in your **private repo**, in the `Lab_04/` subdirectory.
- **On Canvas:** compress the `Lab_04/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Problem-Solving Approach** (SLO 1) | Is SNP vs indel decided correctly, and are the right columns used? |
| **Correctness or Functionality** (SLO 2) | Does it run and match `expected_output.txt`? |
| **Error Handling or Testing** (SLO 3) | Is the `test_classify` self-test completed and passing? |
| **Documentation** (SLO 3) | Is the AI-use disclosure filled in honestly (or 'No AI used')? |

**How to earn points**

- **Exemplary / Proficient:** the summary is correct, the self-test is completed and passes, and the AI-use disclosure is filled in honestly. Using AI is fine here — hiding it is not.

**How to lose points**

- **Needs Improvement:** the self-test is left incomplete, SNP/indel classification is off, or the disclosure is missing.
- **Unsatisfactory:** the script does not run, or the classification is largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.

> This lab operationalizes the AI policy: disclosure + validation. Award the Error-Handling/Testing and Documentation criteria based on the self-test and the disclosure, not on whether AI was used.
