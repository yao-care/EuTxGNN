---
layout: default
title: Ramucirumab
parent: AI Predictions (L5)
nav_order: 506
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Ramucirumab: predicted new indication Uterine ligament adenocarcinoma (evidence level L5). Approved use: Advanced gastric cancer or gastro-oesophageal junction adenocarcinoma…"
monitor_inn: "Ramucirumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "cervical adenosquamous carcinoma, glassy cell variant", "uterine ligament endometrioid adenocarcinoma", "uterine ligament clear cell adenocarcinoma", "uterine ligament mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
---

# Ramucirumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
{: .fs-6 .fw-300 }

---

## Table of Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmacist Assessment Report

</div>

## Ramucirumab: From Gastric Cancer to Uterine Ligament Adenocarcinoma
{: .text-alpha }

## One-Sentence Summary

Ramucirumab (Cyramza) is originally used to treat advanced gastric or gastro-oesophageal junction adenocarcinoma, metastatic colorectal cancer, non-small cell lung cancer and hepatocellular carcinoma.
The TxGNN model predicts it may be effective for **uterine ligament adenocarcinoma**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Advanced gastric cancer or gastro-oesophageal junction adenocarcinoma (with paclitaxel or as monotherapy after prior chemotherapy); also metastatic colorectal cancer, non-small cell lung cancer and hepatocellular carcinoma |
| Predicted New Indication | Uterine ligament adenocarcinoma |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ramucirumab: "Ramucirumab is a VEGFR2 antagonist that specifically binds VEGFR2 and blocks binding of VEGFR ligands, VEGF-A, VEGF-C, and VEGF-D. As a result, ramucirumab inhibits ligand-stimulated activation of VEGFR2, thereby inhibiting ligand-induced proliferation, and migration of human endothelial cells. Ramucirumab inhibited angiogenesis in an in vivo animal model." ([DailyMed: Cyramza (ramucirumab) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6080942-dee6-423e-b688-1272c2ae90d4), label version 2026-06-09; accessed 2026-11-19.) Ramucirumab is known to be a VEGFR-2 antagonist, an anti-angiogenic antibody. Its efficacy in gastric, colorectal, lung and liver cancers is established, and mechanistically it may be applicable to adenocarcinomas that depend on VEGF signalling.

Adenocarcinomas of the gynaecologic tract, including the uterine ligament, can depend on VEGF-driven blood vessel growth, so blocking VEGFR-2 is biologically plausible. However, this link rests only on the high TxGNN score (0.9995) and a general anti-angiogenic rationale. No entity-specific studies were found, and the mechanism could not be cross-checked against a recorded mechanism of action.

Other top-ranked predictions are also gynaecologic adenocarcinomas, all with the same prediction-only evidence and scores between 0.9994 and 0.9995:
- Endocervical carcinoma
- Adenoid cystic carcinoma of the cervix uteri
- Uterine ligament serous, endometrioid, clear cell and mucinous adenocarcinomas
- Signet ring cell and intestinal variants of cervical mucinous adenocarcinoma
- Cervical adenosquamous carcinoma, glassy cell variant

For the signet ring and intestinal mucinous variants, there is a loose histological analogy to gastrointestinal adenocarcinomas where ramucirumab is approved. This analogy is indirect and does not establish activity in the cervix.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002829 | Cyramza | ramucirumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-ramucirumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Cyramza (EMA product number EMEA/H/C/002829), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Gastric cancer
> Cyramza in combination with paclitaxel is indicated for the treatment of adult patients with advanced gastric cancer or gastro-oesophageal junction adenocarcinoma with disease progression after prior platinum and fluoropyrimidine chemotherapy (see section 5.1).

Source: [Cyramza — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cyramza-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002829; product information updated 16/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-ramucirumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-VEGFR-2 monoclonal antibody), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 interactions in total; the first 20 are shown in the data compiled for this report. Most listed are Major-level and involve agents that affect bleeding or clotting:
  - Acetylsalicylic acid
  - Anticoagulants and antithrombotics, including apixaban, betrixaban, bivalirudin, dalteparin, defibrotide, antithrombin III and caplacizumab
  - Antiplatelet agents, including clopidogrel, cilostazol, cangrelor and abciximab
  - Thrombolytic: alteplase
  - Other Major-level interactions: deferasirox, ibritumomab tiuxetan and tositumomab (including I-131)
  - Moderate-level interactions: dexfenfluramine, fenfluramine and sibutramine

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a high model score and general anti-angiogenic plausibility. There are no clinical trials or publications for any of the predicted gynaecologic adenocarcinoma entities (Evidence Level L5).

<!-- review:begin eu-lic-20261031-ramucirumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials or publications for any of the predicted gynaecologic adenocarcinoma entities (Evidence Level L5). In addition, the only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-ramucirumab-1 -->

**To proceed, the following is needed:**
- Literature and trial searches (including case reports and cervical or endometrial cancer anti-angiogenic data) for the predicted entities
- Detailed mechanism of action data (MOA)
- Safety information from the SmPC (warnings and contraindications)
- Clarification of the current EU regulatory status and available formulations
- Assessment of route compatibility and similarity to the original indications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyramza (ramucirumab) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6080942-dee6-423e-b688-1272c2ae90d4) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Cyramza added as a quotation | Added a sourced section | [Cyramza — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cyramza-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

