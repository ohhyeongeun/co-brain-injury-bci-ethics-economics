# co-brain-injury-bci-ethics-economics

**Multidisciplinary Care, Brain–Computer Interfaces, and Corporate Ethics Economics in Carbon Monoxide-Induced Brain Injury**  
*일산화탄소 중독 뇌 손상 환자를 위한 다학제 돌봄, 뇌-컴퓨터 인터페이스(BCI) 보조기술, 보건경제학 및 기업 윤리 신호이론 연구*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25415437.svg)](https://doi.org/10.5281/zenodo.25415437)
[![Paper License: CC BY 4.0](https://img.shields.io/badge/Paper-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)

- **Author:** Hyeon-Geun Oh (`오현근`)
- **Affiliation:** Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea
- **ORCID:** [https://orcid.org/0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)
- **Version:** `0.2.0` (Open-Access Working Paper). The Zenodo record below still holds v0.1.0.
- **Languages:** [English (original)](paper/paper.pdf) · [简体中文](paper/paper.zh.pdf) · [한국어 요약](PAPER.md)
- **License:** Dual license — **MIT** for code/models/scripts (`simulations/`) · **CC-BY-4.0** for paper text & figures (`paper/`, `PAPER.md`, `README.md`, `submission/`, `simulations/figures/`)

> **Educational & Non-Clinical Disclaimer / 의학적 면책 고지**  
> This repository is an open-access academic synthesis and illustrative economic model for educational and research purposes only. It is **not** individualized medical advice, diagnosis, or treatment. Always consult qualified clinicians for patient care decisions.  
> 본 저장소는 학술·교육 목적의 문헌 종합 및 예시적 경제성 시뮬레이션입니다. 개별 환자에 대한 의학적 진단·처방·치료 지침이 아니며, 실제 환자 돌봄과 치료는 반드시 담당 전문 의료진과 상의하시기 바랍니다.

---

## Repository Structure

```text
.
├── paper/
│   ├── paper.tex              # Full LaTeX manuscript (English original)
│   ├── paper.zh.tex           # Chinese translation (build with XeLaTeX)
│   └── references.bib         # BibTeX bibliography, 26 entries (DOIs/PMIDs)
├── simulations/
│   ├── verify_model.py        # Reproducible CEA + CSR signaling model & pytest suite
│   └── figures/               # Generated PNG figures (run verify_model.py to rebuild)
├── submission/
│   └── PREPRINT_CHECKLIST.md  # AI-assistance disclosure & Zenodo/OSF/medRxiv notes
├── PAPER.md                   # Web-readable paper with Korean abstract/summary
├── CITATION.cff               # Citation File Format (v0.2.0)
├── LICENSE                    # Dual MIT + CC-BY-4.0 notice
├── .gitignore
└── README.md
```

---

## Reproduce Quantitative Model & Figures

```bash
python3 -m pip install numpy matplotlib pytest
python3 simulations/verify_model.py        # add --zh for the Chinese figures
pytest -v simulations/verify_model.py
```

Key verified outputs (illustrative 5-year horizon, WTP = `$50,000`/QALY, 3% discount rate, caregiver shadow wage = `$15`/hr):
- **Open-Source AAC + IoT:** Societal INMB `+$48,485` (ICER `−$25,621`/QALY, dominant)
- **Hybrid EEG + Eye-Track BCI:** Societal INMB `+$52,436` (ICER `−$7,249`/QALY, dominant)
- **Endovascular BCI (Stentrode-class):** Payer INMB `−$62,942` → Societal INMB `+$5,525` (ICER `$46,452`/QALY). Turns negative without caregiver QALYs or below 1.78 saved hours a day
- **CSR Signaling Game:** Critical third-party audit/exposure probability `p* = 0.311` above which a *capable* firm prefers a verifiable commitment. A less capable firm also prefers commitment at the baseline (3.40 vs. 3.35 for washing), since baseline p = 0.65 already exceeds the 0.644 threshold at which washing becomes its worse option.

---

## Build LaTeX Manuscript / Package for arXiv or Zenodo

```bash
python3 simulations/verify_model.py
cd paper
pdflatex paper.tex
bibtex paper
pdflatex paper.tex
pdflatex paper.tex
```

For **arXiv** tarball packaging, place `paper/paper.tex`, `paper/references.bib` (or generated `paper.bbl`), and `simulations/figures/*.png` into a single clean archive (adjusting `\includegraphics` paths to relative flat paths if required). For **Zenodo DOI minting**, create a GitHub Release tagged `v0.1.0` after enabling Zenodo–GitHub integration (see [`submission/PREPRINT_CHECKLIST.md`](submission/PREPRINT_CHECKLIST.md)).

---

## How to Cite

> Oh, H.-G. (2026). *Multidisciplinary Care, Brain-Computer Interfaces, and Corporate Ethics Economics in Carbon Monoxide-Induced Brain Injury* (Version v0.1.0). Zenodo. https://doi.org/10.5281/zenodo.25415437

```bibtex
@article{oh2026cobraininjurybci,
  author       = {Oh, Hyeon-Geun},
  title        = {Multidisciplinary Care, Brain-Computer Interfaces, and Corporate Ethics Economics in Carbon Monoxide-Induced Brain Injury},
  year         = {2026},
  version      = {v0.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25415437},
  url          = {https://doi.org/10.5281/zenodo.25415437}
}
```

---

## Privacy & Ethics Statement

Zero patient-identifiable information (PII) or private medical records exist in this repository. All simulation parameters are transparent, synthetic scenario assumptions.
