# Ontology Engineering, `W3C SHACL` Shapes, `LinkML`, and `CUE` / `JSON Schema` Compilation

[← `Ontologies & Schemas` Master README](../README.md) · [📊 `43`-Entry Catalog CSV](../data/domain-ontologies-catalog.csv) · [🏢 `Startups, Companies & Labs`](../ecosystem-and-adopters/companies-startups-and-institutions.md) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Modern **polyglot schema & ontology toolchains** bridge W3C semantic graphs (`OWL 2`, `RDF`, `JSON-LD`, `SHACL`) directly with software-engineering types (`Pydantic`, `TypeScript`, `SQL` DDL, `CUE` value lattices, and `JSON Schema`).

---

## Modern Ontology Modeling, Validation & Compilation Toolstack

| Tool / Standard | Steward & Origin | Role & Core Strength | License & Repo |
| :--- | :--- | :--- | :--- |
| **[W3C `SHACL`](https://www.w3.org/TR/shacl/) (`pySHACL`, Jena, RDF4J `ShaclSail`, TopBraid)** | W3C (`pySHACL`: CSIRO/KurrawongAI [🇦🇺 Australia](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/au-australia.md); `TopBraid`: [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Closed-world graph constraint validation (`sh:minCount`, `sh:datatype`, `sh:pattern`, `sh:minInclusive`, `SHACL-SPARQL`) | W3C / Apache-2.0 ([`RDFLib/pySHACL`](https://github.com/RDFLib/pySHACL)) |
| **[LinkML](https://linkml.io/)** *(Linked Data Modeling Language)* | Monarch Initiative / LBNL ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Author one YAML metamodel; compile simultaneously to **`Pydantic`**, **`JSON Schema`**, **`OWL 2`**, **`SHACL`**, **`ShEx`**, **`SQL` DDL**, and **`JSON-LD` `@context`** | Apache-2.0 ([`linkml/linkml`](https://github.com/linkml/linkml)) |
| **[CUE (`cuelang`)](https://cuelang.org/) & [JSON Schema](https://json-schema.org/)** | CUE Labs (Marcel van Lohuizen, [🇨🇭 Switzerland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ch-switzerland.md), ex-Google Borg `BCL`) & OpenJS | Order-independent **type-and-value lattice unification** (`CUE` merges schemas, policies, and concrete JSON data in one commutative lattice) + industry-wide REST/MCP tool-argument validation (`JSON Schema 2020-12`) | Apache-2.0 (`cuelang/cue`) |
| **[Protégé](https://protege.stanford.edu/) & [WebProtégé](https://webprotege.stanford.edu/)** | Stanford BMIR ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Visual `OWL 2` ontology IDE paired with live `ELK` / `HermiT` DL consistency & unsatisfiable-class explanation debugging | BSD-2-Clause ([`protegeproject/protege`](https://github.com/protegeproject/protege)) |
| **[OBO `ROBOT`](http://robot.obolibrary.org/)** | OntoDev / OBO Foundry ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | CLI & JVM library automating `reason`, `verify`, `extract` (`MIREOT` module slimming), `diff`, and `report` in GitHub Actions CI | BSD-3-Clause ([`ontodev/robot`](https://github.com/ontodev/robot)) |
| **[Oxigraph](https://github.com/oxigraph/oxigraph) & [RDFLib](https://github.com/RDFLib/rdflib)** | Thomas Pellissier Tanon ([🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md)) & RDFLib Maintainers | Fast embedded Rust `RocksDB` SPARQL 1.1 triple store (`pyoxigraph` Python bindings) and standard Python RDF/JSON-LD toolkit | MIT / Apache-2.0 / BSD-3 |

---

## Architectural Best Practice: `OWL 2 EL` for Inference + `SHACL` / `CUE` for Gatekeeping

Never rely on Open-World `OWL` cardinality restrictions alone to catch missing parameters in an AI agent's tool call (`OWL` assumes missing properties simply exist unknown elsewhere!). Pair:
1. **`OWL 2 EL` / `Datalog`** to expand `rdfs:subClassOf` hierarchies (`Lisinopril` $\sqsubseteq$ `ACEInhibitor`), **AND**
2. **`W3C SHACL` / `LinkML` / `CUE`** to enforce closed-world pre-execution completeness, numeric bounds, and provenance presence (`prov:wasDerivedFrom`).
