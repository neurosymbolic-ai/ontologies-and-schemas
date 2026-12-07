# Financial & Corporate Ontologies: `EDM Council FIBO`, `ISO 20022`, `GLEIF LEI`, and `XBRL`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Financial institutions operate under zero-tolerance regulatory reporting (`BCBS 239`, `DORA`, `MiFID II`, `SEC`). Replacing ad-hoc prompt schemas with open financial ontologies enables provable Ultimate Beneficial Ownership (`UBO`) traversal, derivative contract verification, and cross-ledger reconciliation.

---

## Core Financial Ontologies & Data Standards

| Standard / Ontology | Steward | Formalism | Primary Enterprise Use Case | Official Source |
| :--- | :--- | :--- | :--- | :--- |
| **[FIBO](https://spec.edmcouncil.org/fibo/)** *(Financial Industry Business Ontology)* | EDM Council / OMG | `OWL 2` + `RDF` + `SHACL` + `SKOS` (`MIT` open source on GitHub) | Canonical semantics for corporate legal entities, equity/debt instruments, derivatives, loans, and market indices | [`edmcouncil/fibo`](https://github.com/edmcouncil/fibo) |
| **[GLEIF LEI RDF](https://www.gleif.org/en/lei-data/gleif-golden-copy)** | Global Legal Entity Identifier Foundation | `RDF` / `JSON-LD` (`Level 1` identity + `Level 2` parent ownership) | Deterministic `Datalog` / `SPARQL` transitive Ultimate Beneficial Owner (`UBO`) & sanctions screening | https://www.gleif.org/ |
| **[ISO 20022](https://www.iso20022.org/)** | ISO / SWIFT | `XML Schema` / `ASN.1` / `JSON` + conceptual e-Repository metamodel | Global interbank clearing, payments (`pacs.008`), cash management & structured remittance validation | https://www.iso20022.org/ |
| **[XBRL (`IFRS` & `US-GAAP` Taxonomies)](https://www.xbrl.org/)** | XBRL International / FASB / IASB | Dimensional taxonomies + calculation/formula linkbases (`xBRL-JSON`) | Machine-verifiable corporate balance-sheet, income-statement & ESG disclosure arithmetic | https://www.xbrl.org/ |
