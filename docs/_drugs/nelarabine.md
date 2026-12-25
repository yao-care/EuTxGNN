---
layout: default
title: Nelarabine
parent: AI Predictions (L5)
nav_order: 422
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "Nelarabine"
predicted_indications: ["relapsing-remitting multiple sclerosis"]
description: "Nelarabine: predicted new indication Relapsing-remitting multiple sclerosis (evidence level L5). Approved use: Nelarabine is indicated for the treatment of patients with T-cell acu…"
---

# Nelarabine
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

## Nelarabine: Relapsing-remitting multiple sclerosis
{: .text-alpha }

## One-Sentence Summary

Nelarabine is a purine nucleoside analogue originally used to treat relapsed or refractory T-cell acute lymphoblastic leukaemia (T-ALL) and T-cell lymphoblastic lymphoma (T-LBL).
The TxGNN model predicts it may be effective for **relapsing-remitting multiple sclerosis**, but **no clinical trials and no publications** currently support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Nelarabine is indicated for the treatment of patients with T-cell acute lymphoblastic leukaemia (T-ALL) and T-cell lymphoblastic lymphoma (T-LBL) whose disease has not responded to or has relapsed following treatment with at least two chemotherapy regimens. Due to the small patient populations in th |
| Predicted New Indication | Relapsing-remitting multiple sclerosis |
| TxGNN Prediction Score | 0.9943 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for nelarabine: "Nelarabine is a prodrug of the deoxyguanosine analogue 9-β- D -arabinofuranosylguanine (ara-G), a nucleoside metabolic inhibitor. Nelarabine is demethylated by ADA to ara-G, mono-phosphorylated by deoxyguanosine kinase and deoxycytidine kinase, and subsequently converted to the active 5’-triphosphate, ara-GTP." ([DailyMed: Arranon (nelarabine) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9051de-5c4d-4c0f-8c19-e15214498cca), label version 2025-03-31; accessed 2026-11-19.) Nelarabine is known to be a purine nucleoside analogue that is selectively toxic to T-lymphoblasts, and its efficacy in T-cell malignancies has been established.

The only plausible link is class-level. Other lymphocyte-depleting purine analogues, such as cladribine, are used in multiple sclerosis, so a drug that depletes lymphocytes could in theory resemble them. The prediction is therefore best viewed as a hypothesis from the TxGNN model (deep learning), whose score may reflect similarities the model learned between related diseases, not biological evidence, and it is not a mechanistically supported one.

The hypothesis also has a serious problem. Nelarabine carries a known severe neurotoxicity warning, including demyelination and Guillain-Barré-like ascending neuropathy. Applying it to a demyelinating disease of the central nervous system is highly unfavourable, and the knowledge graph also lists demyelinating disease and inflammatory demyelinating polyradiculoneuropathy among its contraindication-related conditions.

## Clinical Trial Evidence

Currently no related clinical trials registered for relapsing-remitting multiple sclerosis.

## Literature Evidence

Currently no related literature available for relapsing-remitting multiple sclerosis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000752 | Atriance | nelarabine | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-nelarabine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Atriance (EMA product number EMEA/H/C/000752), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Nelarabine is indicated for the treatment of patients with T-cell acute lymphoblastic leukaemia (T-ALL) and T-cell lymphoblastic lymphoma (T-LBL) whose disease has not responded to or has relapsed following treatment with at least two chemotherapy regimens.
> Due to the small patient populations in these disease settings, the information to support these indications is based on limited data.

Source: [Atriance — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/atriance-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000752; product information updated 09/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-nelarabine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (purine nucleoside antimetabolite) |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver and renal function, and neurological assessment |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Conditions linked to the drug in the knowledge graph (contraindication edges, not label text)**: liver failure, epilepsy, thrombocytopenia, neutropenia, agranulocytosis, peripheral nervous system disease, peripheral neuropathy, anaemia, macrocytic anaemia, hyperbilirubinaemia (including hereditary forms and Gilbert syndrome), impaired renal function, learning disability, intellectual disability, demyelinating disease, and inflammatory demyelinating polyradiculoneuropathy.
- **Drug Interactions**: The interaction query returned 100 records. Among those listed, the **Major** interactions are bupropion, deferiprone, iopamidol, iohexol and samarium (153Sm) lexidronam. **Moderate** interactions include metronidazole, tinidazole, secnidazole, benznidazole, disulfiram, chloroquine, hydroxychloroquine, rosuvastatin, simvastatin, palifermin, strontium-89 chloride, lindane, and the bowel-preparation products picosulfuric acid, sodium sulfate and polyethylene glycol with electrolytes.

Label-based warnings and contraindications are not available in the compiled data. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no trials or literature. Nelarabine's neurotoxicity, including demyelination, runs directly against the proposed use in multiple sclerosis.

<!-- review:begin eu-lic-20261106-nelarabine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Nelarabine's neurotoxicity, including demyelination, runs directly against the proposed use in multiple sclerosis. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-nelarabine-1 -->

**To proceed, the following is needed:**
- Label warnings and contraindications from the EMA product information
- Mechanism of action data
- Preclinical evidence that nelarabine is neurologically safe and active in demyelinating disease models
- A benefit-risk comparison against approved lymphocyte-depleting MS therapies

## Other Predictions (For Reference)

Nine further predictions were reviewed. All are rated **Hold**.

| Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Arranon (nelarabine) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9051de-5c4d-4c0f-8c19-e15214498cca) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Atriance added as a quotation | Added a sourced section | [Atriance — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/atriance-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

