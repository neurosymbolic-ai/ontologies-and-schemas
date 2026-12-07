# Provenance (`W3C PROV-O`), Units (`QUDT`), and Foundational Upper Ontologies (`BFO`, `DOLCE`, `Wikidata`)

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

When combining multiple domain ontologies—or auditing *which* document, sensor, model, and rule produced an autonomous agent decision—teams rely on **Provenance Ontologies**, **Physical Unit Ontologies**, and **Foundational (Top-Level) Ontologies**.

---

## 1. Mandatory Agent Audit-Trail Standard: `W3C PROV-O`
- **Specification:** https://www.w3.org/TR/prov-o/
- **Core Triangle (`Entity` $\leftarrow$ `Activity` $\leftarrow$ `Agent`):**
  - `prov:Entity`: Any input document, SQL row, symbolized span, or derived decision artifact.
  - `prov:Activity`: The exact extraction pass, solver execution (`Z3`/`Datalog`), or tool call (`prov:startedAtTime`, `prov:used`).
  - `prov:Agent`: The responsible software component, model checkpoint, or human approver (`prov:wasAttributedTo`, `prov:actedOnBehalfOf`).
- Recording a `PROV-O` `JSON-LD` subgraph for every agent step provides turnkey **EU AI Act Article 12** record-keeping and trace auditability.

## 2. Physical Quantities & Dimensional Safety: `QUDT`
- **[QUDT (`Quantities, Units, Dimensions and Types`)](https://qudt.org/)** (`CC BY 4.0`, [`qudt/qudt-public-repo`](https://github.com/qudt/qudt-public-repo)): Formalizes dimensional analysis and exact conversion multipliers (`mg` vs. `mcg`, `kWh` vs. `MJ`, `mL/min`), preventing catastrophic unit-mismatch bugs across engineering and clinical pipelines.

## 3. Foundational Upper Ontologies (`ISO/IEC 21838`)
- **[Basic Formal Ontology (`BFO 2020` — `ISO/IEC 21838-2`)](https://basic-formal-ontology.org/)** ([`BFO-ontology/BFO-2020`](https://github.com/BFO-ontology/BFO-2020)): Cleanly partitions reality into **Continuants** (objects/qualities/roles that persist through time) vs. **Occurrents** (processes/events that unfold in time); anchors `OBO Foundry`, `Industrial Ontologies Foundry (IOF)`, and defense intelligence ontologies.
- **[DOLCE (`ISO/IEC 21838-3`)](http://www.loa.istc.cnr.it/dolce/overview.html):** Cognitive/linguistic descriptive upper ontology distinguishing physical endurants from social/legal artifacts.
- **[Wikidata Ontology (`Wikibase`)](https://www.wikidata.org/):** Multilingual (`300+` languages) open knowledge base (`110M+` `Q`-items, `P279` *subclass of*, `P31` *instance of*).
