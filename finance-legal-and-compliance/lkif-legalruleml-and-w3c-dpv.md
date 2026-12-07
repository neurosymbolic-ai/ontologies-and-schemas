# Legal, GDPR & EU AI Act Compliance Ontologies: `W3C DPV`, `OASIS LegalRuleML`, and `LKIF`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Deontic reasoning—determining what an autonomous agent or enterprise workflow is **obligated ($O$)**, **permitted ($P$)**, or **prohibited ($F$)** to execute—requires explicit legal and regulatory vocabularies paired with non-monotonic rule engines (`ASP` / `Defeasible Logic` / `Drools`).

---

## Flagship Legal & AI Governance Ontologies

1. **[W3C Data Privacy Vocabulary (`DPV` v2.0 + `AI` / `EU-AIAct` / `GDPR` Extensions)](https://w3c.github.io/dpv/)** (`MIT` / W3C Community Group, [`w3c/dpv`](https://github.com/w3c/dpv)):
   - Machine-readable `RDFS` / `OWL` / `SKOS` / `SHACL` vocabularies encoding **personal data categories**, **legal bases (`GDPR Art. 6 & 9`)**, **processing purposes**, **technical & organizational security measures**, and **`EU AI Act` risk classifications (`High-Risk`, `Prohibited`, `Transparency`, human-oversight obligations)**.
   - Enables automated pre-deployment `SHACL` / `Datalog` checks verifying that no sensitive data Asset enters an unapproved external cloud tool.
2. **[OASIS `LegalRuleML`](https://www.oasis-open.org/committees/legalruleml/) & [`Akoma Ntoso` (`LegalDocML`)](http://www.akomantoso.org/):**
   - Models temporal validity of statutes (*in-force dates*, *jurisdiction*), constitutive vs. prescriptive norms, **defeasibility** (*lex specialis* exceptions overriding general rules), and traceable links back to legislative paragraph URIs.
3. **[`LKIF-Core` (Legal Knowledge Interchange Format)](https://github.com/RinkeHoekstra/lkif-core):**
   - `OWL` upper-legal ontology modeling legal agents, rights, liabilities, contracts, and normative qualifications.
