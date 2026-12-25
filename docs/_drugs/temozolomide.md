---
layout: default
title: Temozolomide
parent: AI Predictions (L5)
nav_order: 597
evidence_level: L5
indication_count: 1
monitor_inn: "Temozolomide"
predicted_indications: ["cauda equina neoplasm"]
last_modified_at: 2026-12-25
description: "Temozolomide: predicted new indication Cauda equina neoplasm (evidence level L5). Approved use: Newly diagnosed glioblastoma multiforme (with radiotherapy…"
---

# Temozolomide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Temozolomide: From Glioblastoma Multiforme to Cauda Equina Neoplasm
{: .text-alpha }

## One-Sentence Summary

Temozolomide is an oral alkylating chemotherapy originally licensed in the EU for glioblastoma multiforme and recurrent malignant glioma.
The TxGNN model predicts it may be effective for **cauda equina neoplasm**, but there are currently **0 registered clinical trials** and only **3 publications** (all case reports, one of which directly concerns a tumour of this region) behind this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Newly diagnosed glioblastoma multiforme (with radiotherapy, then as monotherapy); malignant glioma (glioblastoma multiforme or anaplastic astrocytoma) with recurrence or progression after standard therapy, in children from 3 years, adolescents and adults |
| Predicted New Indication | Cauda equina neoplasm |
| TxGNN Prediction Score | 0.9930 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 5 of 7) |
| Number of Authorizations | 7 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for temozolomide: "Temozolomide is not directly active but undergoes rapid nonenzymatic conversion at physiologic pH to the reactive compound 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide (MTIC). The cytotoxicity of MTIC is thought to be primarily due to DNA alkylation, mainly at the O 6 and N 7 positions of guanine, which causes DNA double strand breaks and results in programmed cell death." ([DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56), label version 2026-02-20; accessed 2026-11-19.) From general pharmacological knowledge, temozolomide is an oral alkylating agent that methylates DNA (at O6-guanine, N7-guanine and N3-adenine). This produces cytotoxic lesions and apoptosis, and its activity depends largely on low expression of the repair enzyme MGMT.

Cauda equina neoplasms are most often myxopapillary ependymomas, which are glial-type tumours of the central nervous system. Because temozolomide is established in malignant gliomas, activity in a related CNS glial tumour is biologically plausible. However, this is an extrapolation. No MGMT status data are available for this tumour type, and the high TxGNN score is a computational prediction rather than clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29270703](https://pubmed.ncbi.nlm.nih.gov/29270703/) | 2018 | Case report | Eur Spine J | Remarkable response to temozolomide in a relapsed spinal myxopapillary ependymoma with multiple recurrences and cerebrospinal dissemination |
| [42760727](https://pubmed.ncbi.nlm.nih.gov/42760727/) | 2026 | Case report | Medicine | Nasal NUT carcinoma with repeated responses to multimodal treatment including radiotherapy; not specific to cauda equina |
| [18706663](https://pubmed.ncbi.nlm.nih.gov/18706663/) | 2009 | Case report | Neuro-Chirurgie | Neuromeningeal cryptococcosis in an immunocompromised child treated for pontine glioma; not an efficacy study for this disease |

The evidence level is L5 because no cited clinical trial or publication provides study-level evidence for the predicted disease itself. The one relevant case report describes a single spinal myxopapillary ependymoma and is anecdotal.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000229 | Temodal | temozolomide | Valid |
| EMEA/H/C/001124 | Temomedac | temozolomide | Valid |
| EMEA/H/C/001125 | Temozolomide Accord | temozolomide | Valid |
| EMEA/H/C/001126 | Temozolomide Teva | temozolomide | Valid |
| EMEA/H/C/002198 | Temozolomide Sun | temozolomide | Valid |
| EMEA/H/C/001127 | Temozolomide Hexal | temozolomide | Withdrawn |
| EMEA/H/C/001128 | Temozolomide Sandoz | temozolomide | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-temozolomide-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Temodal (EMA product number EMEA/H/C/000229), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Temodal is indicated for the treatment of:
> - adult patients with newly-diagnosed glioblastoma multiforme concomitantly with radiotherapy (RT) and subsequently as monotherapy treatment.
> - children from the age of three years, adolescents and adult patients with malignant glioma, such as glioblastoma multiforme or anaplastic astrocytoma, showing recurrence or progression after standard therapy.

Source: [Temodal — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/temodal-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000229; product information updated 18/08/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-temozolomide-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions. The knowledge graph records blood-count-related contraindication relations (see below), suggesting myelosuppression needs attention. |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Haematological parameters (complete blood count), liver function; please refer to the SmPC |
| Handling Protection | Follow local cytotoxic drug handling regulations |

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** The TxGNN knowledge graph records contraindication relations with liver failure, thrombocytopenia, neutropenia, agranulocytosis, anaemia, macrocytic anaemia, pneumocystosis, pancytopenia, lymphopenia, myelodysplastic syndrome, idiopathic aplastic anaemia and aplastic anaemia. These come from the graph, not from the product label, and should be verified against the SmPC.
- **Drug Interactions:** The interaction screen returned 100 records. The main ones listed are naltrexone (Moderate) and levofloxacin (Minor); many others, such as pantoprazole, omeprazole, metformin and morphine, are of unknown severity.

Label warnings and contraindications were not available in the data compiled for this report; please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Temozolomide is well established in glioma, and a CNS glial-tumour extension is plausible. However, the only supporting evidence for cauda equina neoplasm is a single case report, there are no registered trials, and the label safety information is missing. This remains a research question rather than an actionable repurposing candidate.

**To proceed, the following is needed:**
- Review of the EMA SmPC for warnings and contraindications (a blocking gap for safety screening)
- Confirmed mechanism of action data
- A systematic literature search for temozolomide in myxopapillary ependymoma and other cauda equina tumours
- Data on MGMT status in these tumours
- Clinical trial or well-designed observational evidence for this specific disease

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Temodal added as a quotation | Added a sourced section | [Temodal — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/temodal-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

