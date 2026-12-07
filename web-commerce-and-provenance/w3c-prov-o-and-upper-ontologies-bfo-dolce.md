# Provenance (`W3C PROV-O`), Units (`QUDT`) & Foundational Upper Ontologies (`BFO 2020`, `DOLCE`, `UFO/gUFO`)

[← `Ontologies & Schemas` Master README](../README.md) · [📊 `43`-Entry Catalog CSV](../data/domain-ontologies-catalog.csv) · [🏢 `Startups, Companies & Labs`](../ecosystem-and-adopters/companies-startups-and-institutions.md) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

When integrating multiple vertical ontologies—or proving *which* document, sensor, model checkpoint, and rule produced an autonomous decision—architects rely on **Provenance Ontologies**, **Dimensional Unit Ontologies**, and **ISO-standardized Top-Level Upper Ontologies** (complemented by multilingual entity commons in [`wikidata-dbpedia-yago-and-commons.md`](../open-knowledge-graphs/wikidata-dbpedia-yago-and-commons.md)).

---

## 1. Mandatory Agent Audit-Trail Standard: `W3C PROV-O`
- **Specification:** https://www.w3.org/TR/prov-o/ (`OWL 2 RL` / `JSON-LD`)
- **Core Lineage Triangle (`prov:Entity` $\leftarrow$ `prov:Activity` $\leftarrow$ `prov:Agent`):** Records input artifacts, exact solver/model execution timestamps (`prov:used`, `prov:wasGeneratedBy`), and accountable software/human agents (`prov:wasAttributedTo`)—satisfying **EU AI Act Article 12** automatic logging requirements.

## 2. Physical Quantities & Dimensional Safety: `QUDT`
- **[QUDT (`Quantities, Units, Dimensions and Types`)](https://qudt.org/)** (`CC-BY-4.0`, [`qudt/qudt-public-repo`](https://github.com/qudt/qudt-public-repo)): Encodes `7`-base SI dimension vectors and exact conversion multipliers (`mg` vs. `mcg`, `kWh` vs. `MJ`, `mL/min`), blocking unit-mismatch bugs via `SHACL`.

## 3. Foundational Upper Ontologies (`ISO/IEC 21838` & `UFO / OntoUML`)
1. **[Basic Formal Ontology (`BFO 2020` — `ISO/IEC 21838-2`)](https://basic-formal-ontology.org/)** ([`BFO-ontology/BFO-2020`](https://github.com/BFO-ontology/BFO-2020), Barry Smith / NCOR [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)): Realist upper ontology separating **Continuants** (enduring objects, roles, qualities) from **Occurrents** (processes, temporal regions); anchors `300+` **`OBO Foundry`** biomedical and **`Industrial Ontologies Foundry (IOF)`** manufacturing ontologies.
2. **[DOLCE (`ISO/IEC 21838-3`)](http://www.loa.istc.cnr.it/dolce/overview.html)** (Nicola Guarino / CNR-ISTC LOA [🇮🇹 Italy](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/it-italy.md)): Descriptive upper ontology capturing cognitive, linguistic, and social/institutional artifacts.
3. **[Unified Foundational Ontology (`UFO` / `gUFO` & `OntoUML`)](https://github.com/nemo-ufes/gufo)** (Giancarlo Guizzardi et al. — Univ. of Twente [🇳🇱 Netherlands](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md), Free Univ. of Bozen-Bolzano [🇮🇹 Italy](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/it-italy.md) & NEMO UFES [🇧🇷 Brazil](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/br-brazil.md)): Combines modal meta-properties (*Kind*, *SubKind*, *Phase*, *Role*, *Relator*) in `OntoUML` with **`gUFO`** (`OWL 2 DL` + `SHACL` shapes for anti-pattern checking in enterprise conceptual models).
