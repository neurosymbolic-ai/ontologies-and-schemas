# Legal, EU AI Act, GDPR & Cybersecurity Ontologies: `W3C DPV`, `LegalRuleML`, `LKIF`, `MITRE D3FEND` & `STIX 2.1`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 `43`-Entry Catalog CSV](../data/domain-ontologies-catalog.csv) · [🏢 `Startups, Companies & Labs`](../ecosystem-and-adopters/companies-startups-and-institutions.md) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Deontic and security reasoning—determining what an autonomous agent is **obligated ($O$)**, **permitted ($P$)**, or **prohibited ($F$)** to execute, and how cyber threats map onto defensive controls—requires machine-readable regulatory and cybersecurity ontologies paired with deterministic policy engines ([`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)).

---

## 1. Legal, Privacy & AI Governance Ontologies

1. **[W3C Data Privacy Vocabulary (`DPV` v2 + `AI` / `EU-AIAct` / `GDPR` Extensions)](https://w3c.github.io/dpv/)** (`MIT`, [`w3c/dpv`](https://github.com/w3c/dpv), led by Harshvardhan J. Pandit at ADAPT Centre, [🇮🇪 Ireland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ie-ireland.md)):
   - Encodes personal-data categories, `GDPR Art. 6 & 9` legal bases, processing purposes, technical safeguards, and **`EU AI Act` risk tiers (`Prohibited`, `High-Risk`, `Transparency`, `Human Oversight`)** in `RDFS`/`OWL`/`SKOS`/`SHACL`.
2. **[OASIS `LegalRuleML`](https://www.oasis-open.org/committees/legalruleml/) & [`Akoma Ntoso` (`LegalDocML`)](http://www.akomantoso.org/):**
   - Formalizes temporal jurisdiction (*in-force dates*), constitutive vs. prescriptive rules, and **defeasible *lex specialis* exceptions** linked directly to statutory paragraph URIs.
3. **[`LKIF-Core` (Legal Knowledge Interchange Format)](https://github.com/RinkeHoekstra/lkif-core)** (University of Amsterdam, [🇳🇱 Netherlands](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md)):
   - `OWL` ontology modeling legal agents, rights, obligations, contracts, and liabilities.

---

## 2. Cybersecurity & Threat-Defense Ontologies

4. **[MITRE `D3FEND`](https://d3fend.mitre.org/)** (`Apache-2.0` / `BSD`, MITRE Corp. [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md), funded by NSA Cybersecurity Directorate):
   - Full **`OWL 2 DL` cybersecurity knowledge graph** connecting defensive countermeasures (`Harden`, `Detect`, `Isolate`, `Deceive`, `Evict`) to **digital artifacts** (files, network sockets, process memory, IAM tokens) and offensive `MITRE ATT&CK` techniques—enabling deductive inference of which defensive control mitigates which attack path.
5. **[OASIS `STIX 2.1` (Structured Threat Information Expression)](https://oasis-open.github.io/cti-documentation/):**
   - Standardized typed graph schema (`Domain Objects` + `Relationship Objects`: `Indicator`, `Malware`, `ThreatActor`, `AttackPattern`, `CourseOfAction`, `Vulnerability`) exchanged via `TAXII` across global SOCs and security agents.
