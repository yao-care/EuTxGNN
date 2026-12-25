---
layout: default
title: Everolimus
parent: High Evidence (L1-L2)
nav_order: 248
evidence_level: L2
indication_count: 8
monitor_inn: "Everolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "dermatofibrosarcoma protuberans", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "embryonal extrahepatic bile duct rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "prostate embryonal rhabdomyosarcoma"]
last_modified_at: 2026-12-25
description: "Everolimus: predicted new indication liposarcoma (evidence level L2). Approved use: Hormone-receptor-positive advanced breast cancer Afinitor is indicate…"
---

# Everolimus
{: .fs-9 }

Evidence Level: **L2** | Predicted Indications: **8** 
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

## Everolimus: mTOR inhibitor → liposarcoma
{: .text-alpha }

## One-Sentence Summary

Everolimus is an mTOR inhibitor, authorised in the EU under the brand names Afinitor and Votubia (current status: see the Quick Overview and the table under EU Market Information).
The TxGNN model predicts it may be effective for **liposarcoma**, with **1 clinical trial** and **4 publications** retrieved for this prediction. Only one trial and one publication directly study the disease, and both test everolimus in combination with ribociclib.

<!-- review:begin eu-lic-20261201e-everolimus-1 -->

> **Review correction (2026-12-01)**: Originally stated: "marketed in the EU under the brand names Afinitor and Votubia." The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-everolimus-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hormone-receptor-positive advanced breast cancer Afinitor is indicated for the treatment of hormone-receptor-positive, HER2/neu-negative advanced breast cancer, in combination with exemestane, in post-menopausal women without symptomatic visceral disease after recurrence or progression following a n |
| Predicted New Indication | liposarcoma |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L2 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for everolimus: "Everolimus inhibits antigenic and interleukin (IL-2 and IL-15) stimulated activation and proliferation of T and B lymphocytes. In cells, everolimus binds to a cytoplasmic protein, the FK506 Binding Protein-12 (FKBP-12), to form an immunosuppressive complex (everolimus: FKBP-12) that binds to and inhibits the mammalian target of rapamycin (mTOR), a key regulatory kinase." ([DailyMed: Zortress (everolimus) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e082a024-7850-400b-a5c2-2a140612562a), label version 2026-09-16; accessed 2026-11-19.) Based on general knowledge, everolimus inhibits mTORC1, a central regulator of cell growth and proliferation.

Dedifferentiated liposarcoma is characterized by CDK4/MDM2 amplification and frequent activation of PI3K/AKT/mTOR signaling. Blocking mTORC1 with everolimus while blocking CDK4/6 with ribociclib targets two complementary proliferation and survival pathways. Preclinical sarcoma models and combination data make this plausible. However, the pathway rationale has not been confirmed by randomized clinical data, and everolimus has not been tested on its own in this disease.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03114527](https://clinicaltrials.gov/study/NCT03114527) | Phase 2 | Active, not recruiting | 48 | Two-centre, single-arm study of ribociclib plus everolimus in advanced dedifferentiated liposarcoma and leiomyosarcoma after at least one prior systemic therapy. The aim is to measure anti-tumour activity. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37967116](https://pubmed.ncbi.nlm.nih.gov/37967116/) | 2024 | Phase 2 trial report | Clin Cancer Res | Report of the ribociclib plus everolimus Phase 2 study in advanced dedifferentiated liposarcoma and leiomyosarcoma. |
| [36003796](https://pubmed.ncbi.nlm.nih.gov/36003796/) | 2022 | Review | Front Oncol | Sarcoma patient-derived xenograft models used to identify combination therapies with the CDK inhibitor palbociclib. Indirect relevance. |
| [41991999](https://pubmed.ncbi.nlm.nih.gov/41991999/) | 2026 | Preclinical | Oncogene | XPO1 inhibitor KPT-330 disrupts the transcriptional circuitry of dedifferentiated liposarcoma. Not specific to everolimus. |
| [29848686](https://pubmed.ncbi.nlm.nih.gov/29848686/) | 2018 | Preclinical | Anticancer Res | Preclinical combination study of eribulin with other anticancer agents. Indirect relevance. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/001038 | Afinitor | everolimus | Valid |
| EMEA/H/C/002311 | Votubia | everolimus | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-everolimus-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Afinitor (EMA product number EMEA/H/C/001038), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Hormone receptor-positive advanced breast cancer
> Afinitor is indicated for the treatment of hormone receptor-positive, HER2/neu negative advanced breast cancer, in combination with exemestane, in postmenopausal women without symptomatic visceral disease after recurrence or progression following a non-steroidal aromatase inhibitor.

Source: [Afinitor — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/afinitor-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001038; product information updated 01/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-everolimus-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (mTOR inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions; blood counts, liver and renal function, and glucose and lipids are commonly monitored |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The interaction search returned 100 records; the main ones are listed below.
  - **Major**: amphotericin B (including the lipid complex), aprepitant, dexamethasone, clarithromycin.
  - **Moderate**: several antidiabetic drugs, including metformin, acarbose, alogliptin, canagliflozin, dapagliflozin, empagliflozin, linagliptin, glimepiride, chlorpropamide, albiglutide and dulaglutide. Others include cimetidine, eliglustat and eluxadoline.
  - **Minor**: zinc sulfate.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only direct evidence is one single-arm Phase 2 study of everolimus combined with ribociclib. The contribution of everolimus alone cannot be separated, and no randomized data exist. Warnings and contraindications from the label are also missing from the data compiled for this report.

**To proceed, the following is needed:**
- Published efficacy results from the Phase 2 study (NCT03114527), ideally with a comparison that isolates everolimus.
- Warnings and contraindications from the SmPC, so that safety can be screened.
- Detailed mechanism-of-action data.
- A safety and interaction management plan, especially for combination use with CDK4/6 inhibitors.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zortress (everolimus) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e082a024-7850-400b-a5c2-2a140612562a) |
| 2026-12-01 | "marketed in the EU under the brand names Afinitor and Votubia." → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Afinitor added as a quotation | Added a sourced section | [Afinitor — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/afinitor-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

