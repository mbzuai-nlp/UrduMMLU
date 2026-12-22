---
license: cc-by-4.0
language:
  - ur
pretty_name: UrduMMLU
size_categories:
  - 10K<n<100K
task_categories:
  - question-answering
  - multiple-choice
tags:
  - urdu
  - mmlu
  - multiple-choice
  - education
  - benchmark
  - low-resource
configs:
  - config_name: default
    data_files:
      - split: test
        path: urdummlu.json
---

<p align="center">
  <img src="logo.png" alt="UrduMMLU" width="120">
</p>

<h1 align="center">UrduMMLU</h1>

<h3 align="center">A Massive Multitask Benchmark for Urdu Language Understanding</h3>

<p align="center">
  <b>Ahmer Tabassum</b><sup>*</sup> · <b>Sarfraz Ahmad</b><sup>*</sup> · <b>Hasan Iqbal</b><sup>*</sup> ·
  <b>Owais Aijaz</b> · <b>Momina Ahsan</b> · <b>Preslav Nakov</b><br>
  MBZUAI · <sup>*</sup>Equal contribution
</p>

<p align="center">
  <a href="https://aclanthology.org/2026.emnlp-main.450/"><img src="https://img.shields.io/badge/Paper-ACL%20Anthology-ED1C24?logo=openaccess&logoColor=white" alt="Paper"></a>
  <a href="https://github.com/mbzuai-nlp/UrduMMLU"><img src="https://img.shields.io/badge/Code-GitHub-181717?logo=github&logoColor=white" alt="Code"></a>
  <a href="https://mbzuai-nlp.github.io/UrduMMLU/"><img src="https://img.shields.io/badge/Project-Website-1F6FEB?logo=googlechrome&logoColor=white" alt="Project Website"></a>
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://img.shields.io/badge/License-CC%20BY%204.0-4B9E46?logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAwIDE2IDE2Ij48cGF0aCBmaWxsPSJ3aGl0ZSIgZD0iTTguNzUuNzVWMmguOTg1Yy4zMDQgMCAuNjAzLjA4Ljg2Ny4yMzFsMS4yOS43MzZjLjAzOC4wMjIuMDguMDMzLjEyNC4wMzNoMi4yMzRhLjc1Ljc1IDAgMCAxIDAgMS41aC0uNDI3bDIuMTExIDQuNjkyYS43NS43NSAwIDAgMS0uMTU0LjgzOGwtLjUzLS41My41MjkuNTMxLS4wMDEuMDAyLS4wMDIuMDAyLS4wMDYuMDA2LS4wMDYuMDA1LS4wMS4wMS0uMDQ1LjA0Yy0uMjEuMTc2LS40NDEuMzI3LS42ODYuNDVDMTQuNTU2IDEwLjc4IDEzLjg4IDExIDEzIDExYTQuNDk4IDQuNDk4IDAgMCAxLTIuMDIzLS40NTQgMy41NDQgMy41NDQgMCAwIDEtLjY4Ni0uNDVsLS4wNDUtLjA0LS4wMTYtLjAxNS0uMDA2LS4wMDYtLjAwNC0uMDA0di0uMDAxYS43NS43NSAwIDAgMS0uMTU0LS44MzhMMTIuMTc4IDQuNWgtLjE2MmMtLjMwNSAwLS42MDQtLjA3OS0uODY4LS4yMzFsLTEuMjktLjczNmEuMjQ1LjI0NSAwIDAgMC0uMTI0LS4wMzNIOC43NVYxM2gyLjVhLjc1Ljc1IDAgMCAxIDAgMS41aC02LjVhLjc1Ljc1IDAgMCAxIDAtMS41aDIuNVYzLjVoLS45ODRhLjI0NS4yNDUgMCAwIDAtLjEyNC4wMzNsLTEuMjg5LjczN2MtLjI2NS4xNS0uNTY0LjIzLS44NjkuMjNoLS4xNjJsMi4xMTIgNC42OTJhLjc1Ljc1IDAgMCAxLS4xNTQuODM4bC0uNTMtLjUzLjUyOS41MzEtLjAwMS4wMDItLjAwMi4wMDItLjAwNi4wMDYtLjAxNi4wMTUtLjA0NS4wNGMtLjIxLjE3Ni0uNDQxLjMyNy0uNjg2LjQ1QzQuNTU2IDEwLjc4IDMuODggMTEgMyAxMWE0LjQ5OCA0LjQ5OCAwIDAgMS0yLjAyMy0uNDU0IDMuNTQ0IDMuNTQ0IDAgMCAxLS42ODYtLjQ1bC0uMDQ1LS4wNC0uMDE2LS4wMTUtLjAwNi0uMDA2LS4wMDQtLjAwNHYtLjAwMWEuNzUuNzUgMCAwIDEtLjE1NC0uODM4TDIuMTc4IDQuNUgxLjc1YS43NS43NSAwIDAgMSAwLTEuNWgyLjIzNGEuMjQ5LjI0OSAwIDAgMCAuMTI1LS4wMzNsMS4yODgtLjczN2MuMjY1LS4xNS41NjQtLjIzLjg2OS0uMjNoLjk4NFYuNzVhLjc1Ljc1IDAgMCAxIDEuNSAwWm0yLjk0NSA4LjQ3N2MuMjg1LjEzNS43MTguMjczIDEuMzA1LjI3M3MxLjAyLS4xMzggMS4zMDUtLjI3M0wxMyA2LjMyN1ptLTEwIDBjLjI4NS4xMzUuNzE4LjI3MyAxLjMwNS4yNzNzMS4wMi0uMTM4IDEuMzA1LS4yNzNMMyA2LjMyN1oiLz48L3N2Zz4%3D" alt="License"></a>
</p>

**UrduMMLU** is a human-curated benchmark of **26,389** multiple-choice questions written
natively in Urdu. Questions come from Pakistani secondary and higher-secondary curricula
(SSC-I to HSSC-II) and cover the humanities, social sciences, STEM, professional studies,
and general knowledge. Unlike machine-translated MMLU variants, every item comes from native
Urdu exam and practice material and was cleaned, deduplicated, and human-verified.

## Dataset at a glance

|           |                                                                                         |
| --------- | --------------------------------------------------------------------------------------- |
| Questions | 26,389                                                                                  |
| Language  | Urdu (`ur`)                                                                             |
| Format    | Single-answer multiple choice, 4 options (A to D)                                       |
| Levels    | SSC-I, SSC-II, HSSC-I, HSSC-II                                                          |
| Domains   | 5 (Humanities, Social Sciences, STEM, Profession, Other), 26 subdomains                 |
| Sources   | 9: Ustad 360, MCQ Times, TestPoint PK, eTest, FBISE, ExamAunty, GoTest, PakMCQs, BISE Multan |

## Pipeline

<p align="center">
  <img src="pipeline.svg" alt="UrduMMLU construction pipeline and domain breakdown" width="100%">
</p>

## Usage

```python
from datasets import load_dataset

ds = load_dataset("MBZUAI/UrduMMLU", split="test")
ex = ds[0]
print(ex["question"], ex["options"], ex["correct_key"])
```

Present `question` and `options`, then compare the model's chosen key with `correct_key`.
The metric is exact-match accuracy, reported overall and by `domain` and `level`.

## Schema

```json
{
  "id": 0,
  "question": "لیوس ایسڈ۔ بیس ری ایکشن کی پروڈکٹ اڈکٹ میں کون سا بانڈ ہوتا ہے؟",
  "options": { "A": "کوویلنٹ بانڈ", "B": "کوآرڈینیٹ کوویلنٹ بانڈ", "C": "میٹلک بانڈ", "D": "آئیونک بانڈ" },
  "correct_key": "B",
  "domain": "STEM",
  "subdomain": "chemistry",
  "level": "SSC-II",
  "length_tier": "long",
  "source": [
    { "name": "BISE Multan 2025", "url": "https://www.bisemultan.edu.pk" }
  ]
}
```

| Field         | Description                                              |
| ------------- | -------------------------------------------------------- |
| `id`          | Integer id, 0 to 26,388                                  |
| `question`    | Question stem in Urdu                                    |
| `options`     | Option key (`A` to `D`) mapped to Urdu answer text       |
| `correct_key` | Key of the correct option                                |
| `domain`      | One of 5 domains                                         |
| `subdomain`   | One of 26 subjects                                       |
| `level`       | `SSC-I`, `SSC-II`, `HSSC-I`, or `HSSC-II`                |
| `length_tier` | `short`, `long`, or `null` (see Limitations)             |
| `source`      | List of `{name, url}` provenance entries                 |

Records are sorted by domain (STEM, Social Sciences, Humanities, Profession, Other), then by
subdomain size within each domain. Full per-subdomain, per-level, and per-source counts are
in [`stats.json`](stats.json).

## Distribution

| Domain          | Questions |     | Level   | Questions |
| --------------- | --------- | --- | ------- | --------- |
| Humanities      | 10,982    |     | SSC-I   | 11,581    |
| Social Sciences | 7,959     |     | SSC-II  | 6,828     |
| STEM            | 5,113     |     | HSSC-I  | 3,863     |
| Other           | 1,362     |     | HSSC-II | 4,117     |
| Profession      | 973       |     |         |           |

## Limitations

- Answer keys follow the source material and the annotation process; rare errors may remain.
- `length_tier` is set only for the 12,759 human-annotated exam items and is `null` for the
  other 13,630.
- Coverage leans toward the humanities and SSC levels, which reflects what native Urdu exam
  content is available.

## License

- Dataset: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Code: [GNU GPL v3.0](https://github.com/mbzuai-nlp/UrduMMLU/blob/main/LICENSE)

## Citation

```bibtex
@inproceedings{tabassum-etal-2026-urdummlu,
    title = "{U}rdu{MMLU}: A Massive Multitask Benchmark for {U}rdu Language Understanding",
    author = "Tabassum, Ahmer  and
      Ahmad, Sarfraz  and
      Iqbal, Hasan  and
      Aijaz, Owais  and
      Ahsan, Momina  and
      Nakov, Preslav",
    editor = "Lee, Hung-Yi  and
      Dev, Sunipa  and
      Li, Junyi Jessy  and
      Elliott, Desmond",
    booktitle = "Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing",
    month = oct,
    year = "2026",
    address = "Budapest, Hungary",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2026.emnlp-main.450/",
    doi = "10.18653/2026.emnlp-main.450",
    pages = "10341--10370",
    ISBN = "979-8-89176-459-0"
}
```
