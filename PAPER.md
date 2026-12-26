# Multidisciplinary Care, Brain–Computer Interfaces, and Corporate Ethics Economics in Carbon Monoxide-Induced Brain Injury

**Author:** Hyeon-Geun Oh (오현근)  
**Affiliation:** Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea  
**ORCID:** [https://orcid.org/0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)  
**Version:** `0.2.0` (Working Paper, December 2026)  
**License:** `MIT` (code/model/scripts) · `CC-BY-4.0` (paper text/figures)

> **교육 및 연구 목적 고지 (Non-Clinical Educational Disclaimer):** 본 워킹페이퍼는 일산화탄소 중독 후 뇌 손상 환자의 회복·돌봄·보조기술·경제성·기업 윤리 신호이론을 학술적으로 종합한 교육 및 연구용 자료입니다. 개별 환자에 대한 의학적 진단, 처방, 치료 권고가 아니며 모든 임상적 결정은 전문 의료진과 상의해야 합니다.

---

## 한국어 요약 (Korean Abstract)

**목적.** 일산화탄소(CO) 중독은 저산소성 허혈성 뇌손상과 지연성 신경학적 후유증(DNS)을 일으켜 일부 생존자에게 심한 운동·언어·실행기능 장애를 남긴다. 이 논문은 (1) 이들에게 적용할 근거가 있는 돌봄과 보조기술은 무엇인지, (2) 보호자 효과를 넣으면 뇌-컴퓨터 인터페이스(BCI)의 가정된 가치가 어떻게 달라지는지, (3) 기업의 보조기술 약속이 언제 ‘윤리 워싱’보다 유리한지를 묻는다.

**방법.** 문헌 26편의 서술적 고찰에 5년 비용효과 모형과 신호 모형을 더했다. 모형의 입력값은 모두 가정이며 측정값이 아니다.

**결과.** 검토한 BCI 연구 가운데 CO 뇌손상 환자를 포함한 것은 없었다. QALY당 5만 달러 기준에서 예시적 혈관내 BCI의 순편익(INMB)은 보험자 관점 −62,942달러에서 사회적 관점 +5,525달러로 바뀐다. 그러나 보호자 QALY를 빼면 −12,794달러가 되고, 하루 돌봄 절감 시간이 2.0시간에서 1.78시간 아래로만 줄어도 이득이 사라진다. 저비용 의사소통 보조기기는 시험한 모든 경우에 양수였다. 신호 모형에서 역량 있는 기업은 적발 확률이 $p^*=0.311$을 넘으면 검증 가능한 약속을 택하고, 역량이 낮은 기업도 기준값에서는 약속 이익 3.40이 워싱 3.35보다 커서 약속을 택한다. 워싱이 차선이 되는 임계값은 약 0.644로, 기준 적발 확률 0.65가 이미 이를 넘는다.

**의의.** 이런 기술의 급여를 논의하기 전에 CO 생존자와 보호자에게서 무엇을 먼저 측정해야 하는지를 보여 준다.

---

## English Abstract

**Purpose.** Carbon monoxide (CO) poisoning can cause hypoxic–ischemic brain injury and delayed neurological sequelae (DNS). This paper asks (1) which care and assistive technologies have evidence applicable to severely affected survivors, (2) how the assumed value of a brain–computer interface (BCI) changes when caregiver effects are counted, and (3) when a firm's assistive-technology commitment is worth more to it than ethics-washing.

**Methods.** A narrative review of 26 sources and two illustrative models. All model inputs are assumptions, not measurements.

**Results.** None of the BCI studies reviewed enrolled patients with CO brain injury. At $50,000/QALY, an illustrative endovascular BCI moves from a payer INMB of −$62,942 to a societal INMB of +$5,525, but the gain disappears without caregiver QALYs (−$12,794) or if caregiver time saved falls from 2.0 to below 1.78 hours a day. Low-cost communication aids stay positive in every case tested. A capable firm prefers a verifiable commitment once the exposure probability exceeds *p\** = 0.311, and a less capable firm also prefers the commitment at the baseline (3.40 against 3.35 for washing), because the baseline exposure probability already exceeds the 0.644 threshold at which washing becomes its worse option.

**Significance.** The results identify what needs to be measured in CO survivors and caregivers before reimbursement is considered.

---

## Quantitative Summary (Reproduced from `simulations/verify_model.py`)

| Assistive Modality | Payer INMB (USD) | Societal INMB (USD) | Societal ICER (USD/QALY) | Break-even Upfront Cost $C_0^*$ (USD) |
|---|---:|---:|---:|---:|
| Open-Source AAC + IoT | $19,267 | $48,485 | −$25,621 | $50,285 |
| Hybrid EEG + Eye-Track BCI | $10,899 | $52,436 | −$7,249 | $64,436 |
| Endovascular BCI (Stentrode-class) | −$62,942 | $5,525 | $46,452 | $100,525 |
| Intracortical Speech/Motor BCI | −$141,681 | −$58,605 | $80,468 | $101,395 |

One-way sensitivity of the 5-year societal INMB (USD):

| Assistive Modality | Base case | No caregiver QALYs | No caregiver time saved | Half patient QALY gain |
|---|---:|---:|---:|---:|
| Open-Source AAC + IoT | 48,485 | 39,326 | 28,426 | 37,036 |
| Hybrid EEG + Eye-Track BCI | 52,436 | 40,987 | 22,348 | 35,263 |
| Endovascular BCI (Stentrode-class) | 5,525 | −12,794 | −44,623 | −24,244 |
| Intracortical Speech/Motor BCI | −58,605 | −81,504 | −118,783 | −95,243 |

---

## Full Manuscript & References

- English (original): [`paper/paper.tex`](paper/paper.tex) · [PDF](paper/paper.pdf)
- 简体中文 (translation): [`paper/paper.zh.tex`](paper/paper.zh.tex) · [PDF](paper/paper.zh.pdf)
- BibTeX bibliography (26 entries): [`paper/references.bib`](paper/references.bib)
- Reproducible quantitative model & tests: [`simulations/verify_model.py`](simulations/verify_model.py)
- Preprint submission & AI-disclosure checklist: [`submission/PREPRINT_CHECKLIST.md`](submission/PREPRINT_CHECKLIST.md)

## Key Verified References (Highlights)
- Mattiuzzi & Lippi (2020), *Hum Exp Toxicol*, DOI: `10.1177/0960327119891214`
- Rose et al. (2017), *Am J Respir Crit Care Med*, DOI: `10.1164/rccm.201606-1275CI`
- Weaver et al. (2002), *N Engl J Med*, DOI: `10.1056/NEJMoa013121`
- Buckley et al. (2011), *Cochrane Database Syst Rev*, DOI: `10.1002/14651858.CD002041.pub3`
- Jeon et al. (2018), *JAMA Neurol*, DOI: `10.1001/jamaneurol.2017.4618`
- Turner-Stokes et al. (2015), *Cochrane Database Syst Rev*, DOI: `10.1002/14651858.CD004170.pub3`
- Wolpaw et al. (2002), *Clin Neurophysiol*, DOI: `10.1016/S1388-2457(02)00057-3`
- Mitchell et al. (2023), *JAMA Neurol*, DOI: `10.1001/jamaneurol.2022.4847`
- Willett et al. (2021, 2023), *Nature*, DOI: `10.1038/s41586-021-03506-2` / `10.1038/s41586-023-06377-x`
- Kirtas et al. (2026), *npj Robotics*, DOI: `10.1038/s44182-026-00117-9`
- Spence (1973), *Q J Econ*, DOI: `10.2307/1882010`
- Porter & Kramer (2011), *Harvard Business Review*, 89(1–2), 62–77
- Delmas & Burbano (2011), *California Management Review*, DOI: `10.1525/cmr.2011.54.1.64`
- Wu, Zhang & Xie (2020), *Management Science*, DOI: `10.1287/mnsc.2019.3340`

## Conclusion

Multidisciplinary rehabilitation has the strongest evidence, although it comes from acquired brain injury in general. Low-cost communication aids were favourable under every assumption tested, which supports trying them first. The endovascular BCI became slightly favourable only when caregiver benefits were counted, and small changes in the assumptions reversed that result. The most important unknowns are the caregiver hours actually saved, caregiver and patient quality of life, and the ability of CO survivors to use a BCI. Until they are measured, none of these thresholds should guide reimbursement or an individual treatment decision.

## AI-Assistance Disclosure

In the revisions of 26 December 2026, Claude (Anthropic) was used to check the bibliographic records against Crossref, compare clinical statements with PubMed abstracts, add the sensitivity analysis and the correction to Model B, draft the revised passages, and prepare the Chinese translation.
