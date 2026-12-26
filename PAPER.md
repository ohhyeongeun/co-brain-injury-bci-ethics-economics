# Multidisciplinary Care, Brain–Computer Interfaces, and Corporate Ethics Economics in Carbon Monoxide-Induced Brain Injury

**Author:** Hyeon-Geun Oh (오현근)  
**Affiliation:** Department of Cadastral Science, Cheongju University, Cheongju, Republic of Korea  
**ORCID:** [https://orcid.org/0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)  
**Version:** `0.1.0` (Working Paper, December 2026)  
**License:** `MIT` (code/model/scripts) · `CC-BY-4.0` (paper text/figures)

> **교육 및 연구 목적 고지 (Non-Clinical Educational Disclaimer):** 본 워킹페이퍼는 일산화탄소 중독 후 뇌 손상 환자의 회복·돌봄·보조기술·경제성·기업 윤리 신호이론을 학술적으로 종합한 교육 및 연구용 자료입니다. 개별 환자에 대한 의학적 진단, 처방, 치료 권고가 아니며 모든 임상적 결정은 전문 의료진과 상의해야 합니다.

---

## 한국어 요약 (Korean Abstract)

일산화탄소(CO) 중독은 급성 저산소성 뇌 손상뿐만 아니라 수일에서 수개월의 잠복기 이후 지연성 신경학적 후유증(DNS)을 유발하여, 일부 생존자에게 심각한 운동·자세 조절 장애, 연하곤란, 인지·언어 기능 저하를 남긴다. 본 오픈액세스 학제간 워킹페이퍼는 스스로 몸을 가누기 어려운 중증 CO 뇌 손상 환자와 보호자에게 실제로 도움이 되는 의학적·공학적·경제적 해법을 세 축으로 통합 정리한다.

1. **임상 및 재활 의학 영역:** 급성기 고압산소치료(HBOT)의 무작위대조시험(RCT) 근거 및 이질성(Weaver et al., 2002; Annane et al., 2011; Cochrane review)을 객관적으로 검토하고, 다학제 신경재활(Turner-Stokes et al., 2015), 자세 유지 및 욕창 예방, 연하곤란·호흡기 관리, 보호자 지원 프로그램의 중요성을 정리한다.
2. **의공학 및 보조기술·BCI 영역:** 저비용 오픈소스 보완대체의사소통(AAC) 및 스마트홈 IoT부터 비침습 하이브리드 EEG·아이트래킹 BCI, 최소침습 혈관내 BCI(Synchron Stentrode, Mitchell et al., 2023), 침습 피질내 음성·필기 디코딩 BCI(Willett et al., 2021; 2023), 기능적 전기자극(FES) 및 소프트 로봇 외골격(Kirtas et al., 2026)의 기술성숙도(TRL)와 실사용 한계를 비교한다.
3. **보건경제학 및 기업 윤리 마케팅(시그널링 이론) 영역:** 재현 가능한 Python 시뮬레이션(`simulations/verify_model.py`)을 통해, 보험자 관점에서는 비용효과성이 낮아 보이는 보조기술·BCI라도 **비공식 보호자의 돌봄 시간 절감과 보호자 QALY**를 반영한 사회적 관점에서는 순편익(INMB)이 극적으로 개선됨을 보인다. 또한 Spence(1973) 신호이론 기반의 게임을 통해, 제3자 검증 확률이 임계치($p^* = 0.311$)를 넘어서면 저렴한 ‘윤리 워싱(ethics-washing)’보다 **오픈소스 공개·독립 검증을 수반한 진정성 있는 공유가치창출(CSV)** 투자가 기업의 브랜드·ESG·인재 확보 측면에서 우월 전략이 됨을 제시한다.

---

## English Abstract

Carbon monoxide (CO) poisoning causes acute hypoxic–ischemic brain injury and delayed neurological sequelae (DNS), leaving severely affected survivors with parkinsonism, ataxia, spasticity, dysphagia, and communication impairments. This open-access interdisciplinary working paper synthesizes (1) evidence-based clinical and rehabilitative care, (2) assistive technology and brain–computer interface (BCI) engineering, and (3) health economics paired with corporate ethics signaling theory.

Using a reproducible Python toy model (`simulations/verify_model.py`, verified with `pytest`), we demonstrate that shifting from a narrow healthcare-payer perspective to a societal perspective incorporating informal caregiver-time savings ($15/hr shadow wage) and caregiver QALYs makes both **Open-Source AAC + IoT** (Societal ICER: **−$25,621/QALY**) and **Hybrid EEG + Eye-Tracking BCI** (Societal ICER: **−$7,249/QALY**) dominant (net cost-saving), and flips an illustrative **Endovascular BCI (Stentrode-class)** from negative payer INMB (**−$62,942**) to positive societal INMB (**+$5,525**) at a $50,000/QALY threshold. In a Spence-style CSR signaling game, third-party audit/exposure probabilities above **$p^* = 0.311$** strictly favor credible, verifiable assistive-tech commitments over cheap ethics-washing.

---

## Quantitative Summary (Reproduced from `simulations/verify_model.py`)

| Assistive Modality | Payer INMB (USD) | Societal INMB (USD) | Societal ICER (USD/QALY) | Break-even Upfront Cost $C_0^*$ (USD) |
|---|---:|---:|---:|---:|
| Open-Source AAC + IoT | $19,267 | $48,485 | −$25,621 | $50,285 |
| Hybrid EEG + Eye-Track BCI | $10,899 | $52,436 | −$7,249 | $64,436 |
| Endovascular BCI (Stentrode-class) | −$62,942 | $5,525 | $46,452 | $100,525 |
| Intracortical Speech/Motor BCI | −$141,681 | −$58,605 | $80,468 | $101,395 |

---

## Full Manuscript & References

- LaTeX source manuscript: [`paper/paper.tex`](paper/paper.tex)
- Verified BibTeX bibliography (26 peer-reviewed entries): [`paper/references.bib`](paper/references.bib)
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

For the illustrative inputs used here, the choice of perspective changed the result: an endovascular interface that loses value for the payer (INMB $-$62{,}942$) becomes slightly positive once caregiver time and quality of life are counted ($+$5{,}525$). Low-cost communication aids were favourable from both sides, which supports offering them first. In the signalling model, honest commitment pays only when outside verification is likely enough ($p>0.311$). These thresholds come from assumed parameters. Cohort data on Korean survivors and their caregivers are needed before any of them can guide reimbursement.

## AI-Assistance Disclosure

In the revision of 26 December 2026, Claude (Anthropic) was used to check the bibliographic records against Crossref, and to draft the added source notes and conclusion.
