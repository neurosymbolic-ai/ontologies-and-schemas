# Ontology Engineering, `W3C SHACL` Shapes, and `LinkML` Polyglot Schema Compilation

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🤖 Auto-Ontology & `LLMs4OL` Frameworks](./auto-ontology-and-ontology-learning-frameworks.md) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Historically, enterprise developers resisted ontologies because authoring raw `RDF/XML` or `OWL` files disconnected semantic models from application `Pydantic` classes, `TypeScript` interfaces, `SQL` DDL, and `JSON Schema`. Modern **polyglot ontology toolchains** eliminate that divide completely.

---

## Modern Ontology Modeling, Validation & Compilation Toolstack

| Tool / Standard | Role | Why AI & Data Engineers Use It | License / Repo |
| :--- | :--- | :--- | :--- |
| **[W3C `SHACL`](https://www.w3.org/TR/shacl/) (`pySHACL`, Jena, RDF4J)** | Closed-World Graph Constraint Language | Validates `RDF` & `JSON-LD` payloads against strict `sh:minCount`, `sh:datatype`, `sh:pattern`, `sh:in`, `sh:minInclusive`, and `SHACL-SPARQL` rules | W3C Standard ([`RDFLib/pySHACL`](https://github.com/RDFLib/pySHACL)) |
| **[LinkML](https://linkml.io/)** *(Linked Data Modeling Language)* | **Single-Source YAML $\rightarrow$ `OWL` + `SHACL` + `JSON-LD` + `Pydantic` + `SQL`** | Author one clean YAML schema; compile simultaneously into Python `Pydantic` / dataclasses, `JSON Schema`, `OWL 2`, `SHACL`, `ShEx`, `SQL` DDL & Markdown docs! | Apache-2.0 ([`linkml/linkml`](https://github.com/linkml/linkml)) |
| **[Protégé](https://protege.stanford.edu/) & [WebProtégé](https://webprotege.stanford.edu/)** | Interactive `OWL 2` Ontology IDE (Stanford BMIR) | Visual class-hierarchy editing paired with live `ELK` / `HermiT` DL consistency & unsatisfiable-class explanation debugging | BSD-2 ([`protegeproject`](https://github.com/protegeproject/protege)) |
| **[OBO `ROBOT`](http://robot.obolibrary.org/)** | CLI & JVM Library for Automated Ontology CI/CD | Automates `reason`, `verify`, `extract` (`MIREOT` slimming of huge ontologies like `SNOMED`/`ChEBI`), `diff`, and `report` inside GitHub Actions | BSD-3 ([`ontodev/robot`](https://github.com/ontodev/robot)) |
| **[RDFLib](https://github.com/RDFLib/rdflib) & [Oxigraph](https://github.com/oxigraph/oxigraph)** | Python & Rust `RDF` / `SPARQL 1.1` / `JSON-LD` Engines | Fast embedded parsing, serialization, and `SPARQL` querying (`Oxigraph` provides a high-speed Rust `RocksDB` backend with `pyoxigraph` Python bindings) | BSD-3 / MIT |

---

## Architectural Best Practice: `OWL 2 EL` for Inference + `SHACL` for Gatekeeping

Never rely on Open-World `OWL` cardinality restrictions alone to catch missing fields in an AI agent's tool call (`OWL` assumes missing properties simply exist unknown elsewhere!). Pair:
1. **`OWL 2 EL` / `Datalog`** to expand `rdfs:subClassOf` hierarchies (e.g., inferring `Lisinopril` $\sqsubseteq$ `ACEInhibitor`), **AND**
2. **`W3C SHACL`** to enforce closed-world pre-execution completeness, numeric bounds, and provenance presence (`prov:wasDerivedFrom`).
