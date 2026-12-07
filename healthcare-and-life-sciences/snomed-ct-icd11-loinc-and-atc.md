# Clinical & Pharmacological Ontologies: `SNOMED CT`, `WHO ATC`, `ICD-11`, `LOINC`, and `RxNorm`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Healthcare is the flagship proving ground for ontology-backed AI: a probabilistic language model must never guess drug-class contraindications or conflate diagnostic codes. Standardized biomedical ontologies encode millions of curated subsumption (`is-a`) and compositional (`has-active-ingredient`, `finding-site`) axioms in polynomial **Description Logic (`OWL 2 EL`)**.

---

## Core Clinical Vocabularies & Their Exact Roles

| Ontology | Steward | Scale & Formalism | Primary Clinical AI Role | Official Link |
| :--- | :--- | :--- | :--- | :--- |
| **[SNOMED CT](https://www.snomed.org/)** | SNOMED International | `360,000+` active concepts (`OWL 2 EL` polyhierarchy) | Granular clinical findings, procedures, body structures & compositional post-coordination (classifiable in `< 1 s` via `ELK`) | https://www.snomed.org/ |
| **[WHO ATC / DDD](https://atcddd.fhi.no/)** | WHO Collaborating Centre | 5-level anatomical-therapeutic-chemical tree (`e.g. A10BA02 = Metformin`, `C09A = ACE inhibitors`) | Deterministic drug-class contraindication rules (e.g., blocking concurrent `C09A` + `C09C` dual RAAS blockade) | https://atcddd.fhi.no/ |
| **[ICD-11](https://icd.who.int/)** | World Health Organization |URI-based Foundation Component + mortality/morbidity linearizations | Global diagnostic billing, epidemiology, and hospital DRG coding | https://icd.who.int/ |
| **[LOINC](https://loinc.org/)** | Regenstrief Institute | `100,000+` laboratory & vital-sign observation codes (`6-part` axial model) | Canonicalizing lab biomarkers (`eGFR`, `HbA1c`, `INR`, `potassium`) & units (`UCUM`) | https://loinc.org/ |
| **[RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/)** & **[UMLS](https://www.nlm.nih.gov/research/umls/)** | US NLM / NIH | Normalized clinical drugs (`Ingredient + Strength + Dose Form`) & `4M+` cross-mapped `CUI` concepts | Bridging brand names, NDCs, SNOMED CT, and drug-interaction knowledge bases | https://www.nlm.nih.gov/research/umls/ |

---

## Neuro-Symbolic Grounding Pattern (Prose $\rightarrow$ Clinical Ontology $\rightarrow$ `SHACL` / `Datalog`)

1. **Symbolize Raw Clinical Prose:** Extract verbatim medication, dosage, unit, and biomarker spans in `22 ms` on CPU via **[`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)**, and link ambiguous clinical mentions to `SNOMED CT` / `UMLS` CUIs via **[`SapBERT`](https://github.com/cambridgeltl/SapBERT)** (see [`neurosymbolic-ai/symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)).
2. **Reason Over `WHO ATC` / `SNOMED CT` Subsumption:** Evaluate hierarchical `is_a` drug-class and renal-threshold invariants deterministically in [`Datalog` or `Z3`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) (run [`../examples/validate_jsonld_shacl_and_prov_demo.py`](../examples/validate_jsonld_shacl_and_prov_demo.py)).
