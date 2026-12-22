<p align="center">
  <img src="assets/logo.svg" alt="UrduMMLU" width="120">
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
  <a href="https://huggingface.co/datasets/MBZUAI/UrduMMLU"><img src="https://img.shields.io/badge/Dataset-Hugging%20Face-FFD21E?logo=huggingface&logoColor=white" alt="Dataset"></a>
  <a href="https://mbzuai-nlp.github.io/UrduMMLU/"><img src="https://img.shields.io/badge/Project-Website-1F6FEB?logo=googlechrome&logoColor=white" alt="Project Website"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL--3.0-4B9E46?logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAwIDE2IDE2Ij48cGF0aCBmaWxsPSJ3aGl0ZSIgZD0iTTguNzUuNzVWMmguOTg1Yy4zMDQgMCAuNjAzLjA4Ljg2Ny4yMzFsMS4yOS43MzZjLjAzOC4wMjIuMDguMDMzLjEyNC4wMzNoMi4yMzRhLjc1Ljc1IDAgMCAxIDAgMS41aC0uNDI3bDIuMTExIDQuNjkyYS43NS43NSAwIDAgMS0uMTU0LjgzOGwtLjUzLS41My41MjkuNTMxLS4wMDEuMDAyLS4wMDIuMDAyLS4wMDYuMDA2LS4wMDYuMDA1LS4wMS4wMS0uMDQ1LjA0Yy0uMjEuMTc2LS40NDEuMzI3LS42ODYuNDVDMTQuNTU2IDEwLjc4IDEzLjg4IDExIDEzIDExYTQuNDk4IDQuNDk4IDAgMCAxLTIuMDIzLS40NTQgMy41NDQgMy41NDQgMCAwIDEtLjY4Ni0uNDVsLS4wNDUtLjA0LS4wMTYtLjAxNS0uMDA2LS4wMDYtLjAwNC0uMDA0di0uMDAxYS43NS43NSAwIDAgMS0uMTU0LS44MzhMMTIuMTc4IDQuNWgtLjE2MmMtLjMwNSAwLS42MDQtLjA3OS0uODY4LS4yMzFsLTEuMjktLjczNmEuMjQ1LjI0NSAwIDAgMC0uMTI0LS4wMzNIOC43NVYxM2gyLjVhLjc1Ljc1IDAgMCAxIDAgMS41aC02LjVhLjc1Ljc1IDAgMCAxIDAtMS41aDIuNVYzLjVoLS45ODRhLjI0NS4yNDUgMCAwIDAtLjEyNC4wMzNsLTEuMjg5LjczN2MtLjI2NS4xNS0uNTY0LjIzLS44NjkuMjNoLS4xNjJsMi4xMTIgNC42OTJhLjc1Ljc1IDAgMCAxLS4xNTQuODM4bC0uNTMtLjUzLjUyOS41MzEtLjAwMS4wMDItLjAwMi4wMDItLjAwNi4wMDYtLjAxNi4wMTUtLjA0NS4wNGMtLjIxLjE3Ni0uNDQxLjMyNy0uNjg2LjQ1QzQuNTU2IDEwLjc4IDMuODggMTEgMyAxMWE0LjQ5OCA0LjQ5OCAwIDAgMS0yLjAyMy0uNDU0IDMuNTQ0IDMuNTQ0IDAgMCAxLS42ODYtLjQ1bC0uMDQ1LS4wNC0uMDE2LS4wMTUtLjAwNi0uMDA2LS4wMDQtLjAwNHYtLjAwMWEuNzUuNzUgMCAwIDEtLjE1NC0uODM4TDIuMTc4IDQuNUgxLjc1YS43NS43NSAwIDAgMSAwLTEuNWgyLjIzNGEuMjQ5LjI0OSAwIDAgMCAuMTI1LS4wMzNsMS4yODgtLjczN2MuMjY1LS4xNS41NjQtLjIzLjg2OS0uMjNoLjk4NFYuNzVhLjc1Ljc1IDAgMCAxIDEuNSAwWm0yLjk0NSA4LjQ3N2MuMjg1LjEzNS43MTguMjczIDEuMzA1LjI3M3MxLjAyLS4xMzggMS4zMDUtLjI3M0wxMyA2LjMyN1ptLTEwIDBjLjI4NS4xMzUuNzE4LjI3MyAxLjMwNS4yNzNzMS4wMi0uMTM4IDEuMzA1LS4yNzNMMyA2LjMyN1oiLz48L3N2Zz4%3D" alt="License"></a>
</p>

**UrduMMLU** is a human-curated benchmark of **26,389** multiple-choice questions written
natively in Urdu. Questions come from Pakistani secondary and higher-secondary curricula
(SSC-I to HSSC-II) and cover the humanities, social sciences, STEM, professional studies,
and general knowledge. Unlike machine-translated MMLU variants, every item comes from native
Urdu exam and practice material and was cleaned, deduplicated, and human-verified.

This repository holds the build pipeline and evaluation code. The dataset is on the
Hugging Face Hub at [`MBZUAI/UrduMMLU`](https://huggingface.co/datasets/MBZUAI/UrduMMLU).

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
  <img src="assets/pipeline.svg" alt="UrduMMLU construction pipeline and domain breakdown" width="100%">
</p>

The 16 stages above run in code as 27 numbered snapshots, `data/1-raw` to `data/27-hf`.
Each stage is a module under `src/<stage>/` that reads one snapshot and writes the next,
so any step can be re-run on its own.

| Phase                | Snapshots                               | What happens                                                                 |
| -------------------- | --------------------------------------- | ---------------------------------------------------------------------------- |
| Collection           | `1-raw` to `3-consolidated`             | Scrape web sources, OCR exam PDFs, merge                                     |
| Normalization        | `4-rtl-aligned` to `14-bidi-isolated`   | Text and schema normalization, exact and fuzzy dedup, bidi isolation         |
| Filtering, sampling  | `15-english-filtered` to `17-batching`  | Drop non-Urdu rows, cap per-subdomain counts, build annotation batches       |
| Annotation           | `18-assignments` to `22-final-combined` | Dual annotation by subject-matched annotators, keep consensus items          |
| Release              | `23-anonymize` to `27-hf`               | Anonymize, final dedup, build eval snapshot and Hugging Face release         |

The last two snapshots are what downstream code uses:

- [`data/26-eval/`](data/26-eval/): evaluation snapshot with the original ids. All eval
  configs read from here. Also holds `mcqs_eval.jsonl` (lm-eval input), `mcqs_dev.json`
  (few-shot pool), and `id_map.json` (id crosswalk to `27-hf`).
- [`data/27-hf/`](data/27-hf/): the published release, sorted by domain and subdomain and
  renumbered from 0. A GitHub Action pushes this folder to the Hub on every change.

## Repository layout

```
UrduMMLU/
├── data/        # pipeline snapshots 1-27
├── src/         # one module per stage, plus ocr/ and analysis/
├── web/         # annotation tool (annotator, admin, preview)
├── docs/        # project website and leaderboard
├── scripts/     # build_site.py, deploy.py, prep_lm_eval.py
├── config.yaml  # API and open-model 0-shot eval config
└── eval.sh      # lm-evaluation-harness runner (1/3/5-shot)
```

## Setup

```bash
git clone git@github.com:mbzuai-nlp/UrduMMLU.git
cd UrduMMLU
pip install -r requirements.txt   # or: uv sync
```

Put API keys for the providers you use (OCR, API-model eval) in a `.env` file at the
project root.

## Evaluation

Present `question` and `options`, then compare the model's chosen key with `correct_key`.
The metric is exact-match accuracy, reported overall and by `domain` and `level`.

```bash
python src/run_experiment.py --config config.yaml   # 0-shot, English and Urdu prompts
bash eval.sh                                         # 1/3/5-shot via lm-evaluation-harness
```

## License

- Code: [GNU GPL v3.0](LICENSE)
- Dataset: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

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
