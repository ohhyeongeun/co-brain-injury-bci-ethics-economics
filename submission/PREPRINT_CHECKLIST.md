# Preprint Submission Checklist (`v0.2.0`)

**Status:** Internal draft ready for author review. **Do NOT submit to external preprint servers automatically.**

## 1. Author & Licensing Metadata Verification
- [x] Canonical author name: `Hyeon-Geun Oh` (`오현근`)
- [x] Affiliation: `Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea`
- [x] ORCID: `https://orcid.org/0009-0007-6327-2520`
- [x] Dual license declared (`MIT` for code/models; `CC-BY-4.0` for manuscript text/figures)
- [x] `CITATION.cff` populated (`version: 0.2.0`)

## 2. Scientific & Ethical Integrity
- [x] Zero patient-identifiable information (PII) or private medical records included
- [x] Explicit non-clinical / educational scope disclaimer present in `README.md`, `PAPER.md`, and `paper/paper.tex`
- [x] All 26 bibliography entries verified against published metadata (DOIs / PMIDs / canonical journals)
- [x] Toy quantitative model clearly labeled as illustrative scenario modeling (not actuarial or clinical trial efficacy data)
- [x] `pytest simulations/verify_model.py` passing with deterministic outputs

## 3. AI-Assistance Disclosure Statement (Copy to Preprint Cover Note)
> During the preparation of this working paper repository, the author used an AI research and writing assistant to assist with literature search triage, BibTeX formatting, Python simulation scaffolding, and LaTeX manuscript drafting/copy-editing. All cited bibliographic records were checked against published metadata (DOIs/PMIDs/journal records), the quantitative verification script was executed and unit-tested locally, and the author assumes full responsibility for the final content, interpretations, and scholarly integrity of the work.

## 4. Target Preprint Repository Eligibility Notes
- **Zenodo (recommended first mint for DOI):** Accepts interdisciplinary working papers, code, and BibTeX archives directly under `MIT` / `CC-BY-4.0`. GitHub Release tag `v0.1.0` can be linked via the Zenodo–GitHub integration to mint a persistent DOI.
- **OSF Preprints:** Accepts interdisciplinary health, engineering, and ethics syntheses without strict clinical-trial formatting gates. Requires author account confirmation and CC-BY-4.0 selection.
- **medRxiv:** Strict scope—primarily accepts clinical research, systematic reviews, and health-economics studies with empirical/methodological human-health protocols; **narrative/interdisciplinary policy + toy-model papers are frequently desk-screened out**. Recommend Zenodo or OSF Preprints for this working paper format.
- **arXiv (`q-bio.NC` / `cs.CY` / `econ.GN`):** May require endorsement for first-time submitters in a category; keep `paper/paper.tex` + `paper/references.bib` + `simulations/figures/` self-contained for tarball packaging.

## 5. Pre-Release Manual Checks for Author
- [ ] Review all Korean/English wording in `PAPER.md` and `README.md`
- [ ] Confirm institutional email address (optional) if required by Zenodo/OSF/arXiv
- [ ] Verify whether `ohhyeongeun/openvoice-aac` should remain omitted or be made public before linking externally
- [ ] Create GitHub Release `v0.2.0` and enable Zenodo archival when ready
