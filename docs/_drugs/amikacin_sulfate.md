---
layout: default
title: Amikacin Sulfate
parent: AI Predictions (L5)
nav_order: 45
evidence_level: L5
indication_count: 10
drugbank_id: DB00479
monitor_inn: "Amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "meningococcemia"]
last_modified_at: 2026-12-23
description: "Amikacin Sulfate: predicted new indication Paratyphoid fever (evidence level L5). Approved use: Arikayce liposomal is indicated for the treatment of non-tuberculous…"
---

# Amikacin Sulfate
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

## Amikacin Sulfate: Paratyphoid fever
{: .text-alpha }

## One-Sentence Summary

Amikacin sulfate is an aminoglycoside antibiotic that blocks bacterial protein synthesis and is marketed in the EU as a liposomal inhaled product.
The TxGNN model predicts it may be effective for **paratyphoid fever**, but the data compiled for this report contain **no clinical trials** and **9 publications**, all of them susceptibility surveys, epidemiology or case reports.
This is a model prediction only, with no direct clinical evidence of benefit.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Arikayce liposomal is indicated for the treatment of non-tuberculous mycobacterial (NTM) lung infections caused by Mycobacterium avium Complex (MAC) in adults with limited treatment options who do not have cystic fibrosis. |
| Predicted New Indication | Paratyphoid fever |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for amikacin sulfate: "Amikacin, an aminoglycoside, binds to the prokaryotic ribosome, inhibiting protein synthesis in susceptible bacteria. It is bactericidal in vitro against Gram-positive and Gram-negative bacteria." ([DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890), label version 2026-07-27; accessed 2026-12-22.) Based on general pharmacology, amikacin is an aminoglycoside that binds the bacterial 30S ribosomal subunit and inhibits protein synthesis. It shows in vitro activity against many Gram-negative Enterobacterales, including Salmonella. This is the likely basis for the model's prediction, since paratyphoid fever is caused by Salmonella Paratyphi.

There are important reasons for caution. Aminoglycosides penetrate cells poorly, and Salmonella survives inside macrophages, so in vitro activity does not reliably translate into clinical benefit. Guidelines do not recommend aminoglycosides for enteric fever. The very high score (0.9982) is a prediction, not evidence of efficacy.

None of the cited studies tests amikacin as a treatment for paratyphoid fever. Under the evidence rules, the level is therefore L5, even though the underlying records label the evidence as L4.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2516600](https://pubmed.ncbi.nlm.nih.gov/2516600/) | 1989 | Clinical report | Mikrobiyoloji Bulteni | Treatment and antibiogram results in 48 patients with paratyphi B infection resistant to classical therapy; the abstract excerpt does not give amikacin-specific outcomes |
| [18383953](https://pubmed.ncbi.nlm.nih.gov/18383953/) | 2007 | Prospective clinical and microbiological study | Journal of the Indian Medical Association | 145 children with blood culture-positive enteric fever; clinical profile and antibiotic sensitivity of S. typhi and S. paratyphi |
| [10505326](https://pubmed.ncbi.nlm.nih.gov/10505326/) | 1999 | Case report | Pediatric Hematology and Oncology | Child with leukemia and paratyphi B acalculous cholecystitis, treated with cefepime, amikacin and granulocyte support; a single case |
| [27407999](https://pubmed.ncbi.nlm.nih.gov/27407999/) | 2007 | Surveillance report | Medical Journal, Armed Forces India | Susceptibility pattern in 45 enteric fever isolates (S. typhi and S. paratyphi A) in northern India; chloramphenicol sensitivity re-emerging |
| [14596347](https://pubmed.ncbi.nlm.nih.gov/14596347/) | 2003 | Epidemiology | The New Microbiologica | Occurrence of S. typhi and S. paratyphi in Jordan, 1988–2000 |
| [30724049](https://pubmed.ncbi.nlm.nih.gov/30724049/) | 2018 | Microbiological study | Pakistan Journal of Biological Sciences | Isolation and identification of S. paratyphi from enteric fever patients in Quetta |
| [26905550](https://pubmed.ncbi.nlm.nih.gov/26905550/) | 2014 | Antibiogram survey | JNMA | Blood culture isolates and antibiotic susceptibility in a teaching hospital |
| [16410091](https://pubmed.ncbi.nlm.nih.gov/16410091/) | 2006 | Case series | Journal of Pediatric Surgery | Four children with splenic abscess managed by drainage and antibiotics; not specific to paratyphoid |
| [8354556](https://pubmed.ncbi.nlm.nih.gov/8354556/) | 1993 | Resistance report | Indian Journal of Pathology & Microbiology | 280 S. typhi isolates, including strains multidrug-resistant yet sensitive to aminoglycosides; concerns S. typhi, not paratyphoid |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005264 | Arikayce liposomal | amikacin sulfate | Valid |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a very high model score and in vitro Gram-negative activity only. No trial or publication tests amikacin as a treatment for paratyphoid fever, and aminoglycosides are poorly suited to intracellular Salmonella and are not guideline-recommended for enteric fever. The only EU product is an inhaled liposomal formulation, which does not suit a systemic enteric infection.

**To proceed, the following is needed:**
- Mechanism of action data and EU label warnings and contraindications (currently missing)
- Controlled clinical or well-designed preclinical evidence of amikacin efficacy against Salmonella Paratyphi, including intracellular activity
- A comparison against current standard therapy (fluoroquinolones, azithromycin, third-generation cephalosporins)
- A suitable systemic formulation and a safety assessment (aminoglycoside toxicity monitoring) for this use

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

