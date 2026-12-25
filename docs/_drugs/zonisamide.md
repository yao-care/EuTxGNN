---
layout: default
title: Zonisamide
parent: AI Predictions (L5)
nav_order: 687
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "Zonisamide"
predicted_indications: ["Tourette syndrome", "trichotillomania", "methemoglobinemia, alpha type", "methemoglobinemia", "Prinzmetal angina", "methemoglobin reductase deficiency", "manic bipolar affective disorder", "fibromyalgia", "conjunctivitis"]
description: "Zonisamide: predicted new indication Tourette syndrome (evidence level L5). Approved use: Zonegran is indicated as: monotherapy in the treatment of partial sei…"
---

# Zonisamide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Zonisamide: Tourette syndrome
{: .text-alpha }

## One-Sentence Summary

Zonisamide is an antiseizure medication, originally used to treat partial seizures in adults with newly diagnosed epilepsy and as add-on therapy in older children and adolescents.
The TxGNN model ranks **Tourette syndrome** as its top prediction, but **no clinical trials and no publications** support this prediction in the data compiled for this report.
Among the other predictions, bipolar disorder has the most supporting literature.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Zonegran is indicated as: monotherapy in the treatment of partial seizures, with or without secondary generalisation, in adults with newly diagnosed epilepsy; adjunctive therapy in the treatment of partial seizures, with or without secondary generalisation, in adults, adolescents, and children aged  |
| Predicted New Indication | Tourette syndrome |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 (model prediction only) |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for zonisamide: "The precise mechanism(s) by which zonisamide exerts its antiseizure effect is unknown. Zonisamide demonstrated anticonvulsant activity in several experimental models. In animals, zonisamide was effective against tonic extension seizures induced by maximal electroshock but ineffective against clonic seizures induced by subcutaneous pentylenetetrazol." ([DailyMed: Zonegran (zonisamide) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d12de43e-3ac3-4335-bc85-70d7366a91eb), label version 2026-09-23; accessed 2026-11-19.) Zonisamide is generally known as a sulfonamide antiseizure drug that acts on voltage-gated sodium channels and T-type calcium channels, and it also weakly modulates dopaminergic and serotonergic transmission. These properties could plausibly relate to the circuitry underlying tics, but this is a hypothesis only.

Nothing in the data supports benefit in Tourette syndrome. On the contrary, a review of antiseizure medication-induced obsessive-compulsive disorder and tic disorder (PMID 36005856) suggests that antiseizure drugs may cause or worsen tic and obsessive-compulsive symptoms. The TxGNN score is high, but it comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or clinical evidence.

For context, the other top-10 predictions fall into three groups:
- **Closest to the original use:** absence epilepsy (evidence level L3). Zonisamide's T-type calcium channel blockade is the same mechanism behind ethosuximide's effect in absence seizures. Small case series and chart reviews report benefit, for example 51% of 45 young patients became free of absence seizures (PMID 15847848).
- **Plausible but with a safety signal:** manic bipolar affective disorder (score 0.9935, evidence level L4). Anticonvulsants are established mood stabilizers, and one open-label study examined bipolar depression (PMID 17163811). However, a case report describes zonisamide-induced mania (PMID 2109869).
- **Likely model artifacts:** methemoglobinemia (three related entries), Prinzmetal angina, conjunctivitis and trichotillomania have no supporting data and no clear mechanistic link. Their TxGNN scores (deep learning model) may reflect similarities the model learned between related diseases, not biological evidence.

<!-- review:begin eu-lic-20261031-zonisamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Fibromyalgia (score 0.9920) has a class-level rationale, since pregabalin and gabapentin are used for it, but its only trial was withdrawn." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-zonisamide-1 -->

---

## Clinical Trial Evidence

Currently no related clinical trials are registered for Tourette syndrome.

For reference, the only trial found among the top-10 predictions concerns fibromyalgia, the ninth-ranked prediction:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00259636](https://clinicaltrials.gov/study/NCT00259636) | Phase 4 | Withdrawn | 0 | Zonisamide vs placebo in patients with fibromyalgia and migraine; withdrawn with no participants, so no efficacy or safety data exist |

---

## Literature Evidence

Currently no related literature is available for Tourette syndrome.

The literature below relates to other predicted indications and is shown for context. The 2022 review on antiseizure medication-induced OCD and tic disorder is also relevant to Tourette syndrome as a safety signal.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36005856](https://pubmed.ncbi.nlm.nih.gov/36005856/) | 2022 | Review | Expert Rev Neurother | Antiseizure medications may induce obsessive-compulsive and tic symptoms (relevant to Tourette syndrome as a risk signal) |
| [35363878](https://pubmed.ncbi.nlm.nih.gov/35363878/) | 2022 | Network meta-analysis | Cochrane Database Syst Rev | Individual participant data comparison of antiepileptic drug monotherapy in epilepsy (absence epilepsy) |
| [23350722](https://pubmed.ncbi.nlm.nih.gov/23350722/) | 2013 | Evidence review (ILAE) | Epilepsia | Evidence levels for antiepileptic drugs as initial monotherapy (absence epilepsy) |
| [24907183](https://pubmed.ncbi.nlm.nih.gov/24907183/) | 2014 | Case series (retrospective) | Epilepsy Res | Zonisamide in drug-resistant juvenile absence epilepsy |
| [15847848](https://pubmed.ncbi.nlm.nih.gov/15847848/) | 2005 | Chart review | Epilepsy Res | 23 of 45 patients aged 18 or younger became free of absence seizures |
| [15634623](https://pubmed.ncbi.nlm.nih.gov/15634623/) | 2004 | Retrospective study | Epileptic Disord | Efficacy and tolerability of zonisamide in juvenile myoclonic epilepsy (15 patients) |
| [17163811](https://pubmed.ncbi.nlm.nih.gov/17163811/) | 2007 | Open-label study commentary | Expert Opin Pharmacother | Open-label pilot of zonisamide for bipolar depression, observing for switch to mania |
| [2109869](https://pubmed.ncbi.nlm.nih.gov/2109869/) | 1990 | Case report | Psychosomatics | Zonisamide-induced mania (safety concern) |
| [22575611](https://pubmed.ncbi.nlm.nih.gov/22575611/) | 2013 | Systematic review | Int J Neuropsychopharmacol | Anticonvulsants in acute bipolar depression |
| [20015083](https://pubmed.ncbi.nlm.nih.gov/20015083/) | 2011 | Systematic review | CNS Neurosci Ther | Whether anticonvulsant treatment of mania is a class effect |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000577 | Zonegran | zonisamide | Valid |
| EMEA/H/C/004127 | Zonisamide Viatris | zonisamide | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-zonisamide-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Zonegran (EMA product number EMEA/H/C/000577), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Zonegran is indicated as:
> - monotherapy in the treatment of partial seizures, with or without secondary generalisation, in adults with newly diagnosed epilepsy (see section 5.1);
> - adjunctive therapy in the treatment of partial seizures, with or without secondary generalisation, in adults, adolescents, and children aged 6 years and above.

Source: [Zonegran — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/zonegran-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000577; product information updated 22/07/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-zonisamide-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these come from network-level drug-disease links, not from label text):
  - Psychiatric: anxiety disorder, neurotic disorder, dysthymic disorder, psychotic disorder, schizophreniform disorder, schizoaffective disorder, mental disorder
  - Kidney and metabolic: kidney disease, nephrolithiasis, acute urate nephropathy, metabolic acidosis, acidosis disorder
  - Liver and gastrointestinal: liver disease, gallbladder disease, diarrheal disease
  - Blood: agranulocytosis, neutropenia and its congenital forms
- **Drug Interactions** (100 interactions recorded; examples):
  - Major: anticholinergics such as atropine, scopolamine, hyoscyamine, glycopyrronium, dicyclomine, trospium and propantheline; metformin
  - Moderate: aprepitant, morphine, dexamethasone, cimetidine, clarithromycin, dronabinol, nabilone, metoclopramide, miconazole
- **Additional signals from the literature:** reports of mania (PMID 2109869) and of tic or obsessive-compulsive symptoms with antiseizure drugs (PMID 36005856). Sulfonamide-related hypersensitivity is a consideration for a sulfonamide drug.

Label-based warnings and contraindications were not available. Please refer to the SmPC for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Tourette syndrome prediction rests on the model score alone, with no trials or publications, and the only related literature points to a possible risk of tics rather than benefit.

**To proceed, the following is needed:**
- Mechanism of action data from DrugBank to assess the mechanistic link
- Label warnings and contraindications from the SmPC for safety screening
- Preclinical or clinical evidence in Tourette syndrome, and an assessment of the tic-induction signal
- Clarification of the market status
- If a nearer-term opportunity is wanted, evaluate **absence epilepsy** first, as it is an adjacent indication with small supportive studies, and compare it with controlled evidence in the guideline sources

<!-- review:begin eu-lic-20261106-zonisamide-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the market status, since both EU authorizations are cancelled" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-zonisamide-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Fibromyalgia (score 0.9920) has a class-level rationale, since pregabalin and gabapentin are used for it, but its only trial was withdrawn" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "since both EU authorizations are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zonegran (zonisamide) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d12de43e-3ac3-4335-bc85-70d7366a91eb) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Zonegran added as a quotation | Added a sourced section | [Zonegran — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/zonegran-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

