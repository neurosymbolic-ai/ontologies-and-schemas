# `HL7 FHIR R5` RDF/ShEx & `OBO Foundry` (`Gene Ontology`, `ChEBI`, `MONDO`)

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

While `SNOMED CT` and `LOINC` define clinical *terminology codes*, **`HL7 FHIR`** defines the **structural resource graph** (`Patient`, `MedicationRequest`, `Observation`, `Condition`), and the **`OBO Foundry`** provides orthogonally engineered open biological ontologies anchored under [`BFO`](../web-commerce-and-provenance/w3c-prov-o-and-upper-ontologies-bfo-dolce.md).

---

## 1. `HL7 FHIR` W3C RDF, `JSON-LD` & `ShEx` Validation
- **Official Specification:** https://hl7.org/fhir/rdf.html
- **Why It Matters for Deterministic AI:** `FHIR R5` ships official **W3C `ShEx` (Shape Expressions)** schemas and `RDF/Turtle` + `JSON-LD` serializations (`fhir.ttl`), allowing clinical AI pipelines to validate every generated `MedicationRequest` or `Observation` payload against closed-world cardinality and value-set bindings before EHR write-back, and join `FHIR` patient graphs directly with `SNOMED CT` `OWL` axioms.

## 2. `OBO Foundry` Flagship Life-Science Ontologies (`CC BY 4.0` / Open)
- **[Gene Ontology (`GO`)](https://geneontology.org/):** Molecular functions, cellular components, and biological processes across species (`OWL 2 EL`).
- **[ChEBI](https://www.ebi.ac.uk/chebi/):** Chemical Entities of Biological Interest—molecular structures, charges, and pharmacological roles.
- **[Human Phenotype Ontology (`HPO`)](https://hpo.jax.org/) & [MONDO](https://mondo.monarchinitiative.org/):** Standardized phenotypic abnormalities and harmonized rare/mendelian disease definitions used in computational genomics.
