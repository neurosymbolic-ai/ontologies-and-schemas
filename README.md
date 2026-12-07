# AI Ontologies, Knowledge Schemas & SHACL Shapes — Industry Catalog & Validation Blueprints [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Vector similarity (`RAG`) retrieves text that *sounds similar*; **Ontologies & Closed-World Schemas** define *what entities exist, how classes inherit constraints (`is-a`), which physical units are compatible, and which preconditions must hold before an AI agent acts*.

Instead of inventing brittle ad-hoc JSON schemas from scratch for every project, engineering teams can ground **RAG, GraphRAG, and Neuro-Symbolic AI** directly in battle-tested international standards—**`Schema.org` (`JSON-LD`)**, **`SNOMED CT`**, **`WHO ATC`**, **`HL7 FHIR`**, **`EDM Council FIBO`**, **`W3C DPV` (GDPR & EU AI Act)**, **`ISA-95` / `OPC UA` / `AAS`**, **`Brick Schema`**, **`W3C PROV-O`**, **`BFO` (`ISO/IEC 21838-2`)**, **`LinkML`**, **`W3C SHACL`**, and automated design-time ontology generators (**`NVIDIA Auto Ontology`**, **`OntoLearner`**, **`OntoGPT`**, **`DeepOnto`**).

$$\text{Raw Docs / Markdown} \;\xrightarrow[\text{json-ld-markdown / GLiNER INT8}]{\textbf{1. Symbolizers}}\; \text{Typed JSON-LD / RDF} \;\xrightarrow[\text{OWL 2 EL + SHACL (This Repo)}]{\textbf{2. Ontologies \& Schemas}}\; \xrightarrow{\textbf{3. Symbolic Engines}}\; \text{Verified Action}$$

> **🧭 Quick Navigation:**
> - **🌐 Interactive Searchable Catalog (GitHub Pages):** [neurosymbolic-ai.github.io/ontologies-and-schemas](https://neurosymbolic-ai.github.io/ontologies-and-schemas/)
> - **📊 Machine-Readable Ontology & Auto-Ontology Catalog (`30` Entries):** [`data/domain-ontologies-catalog.csv`](data/domain-ontologies-catalog.csv)
> - **🐍 Zero-Dependency `JSON-LD` + `SHACL` + `PROV-O` Python Blueprint:** [`examples/validate_jsonld_shacl_and_prov_demo.py`](examples/validate_jsonld_shacl_and_prov_demo.py)
> - **🔗 Companion `neurosymbolic-ai` Repositories:**
>   - **[`neurosymbolic-ai/symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)** — Extract `Schema.org` `JSON-LD` & ontology spans from raw prose in `22 ms` on CPU ([`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)) or compile Markdown into `JSON-LD` ([`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown)).
>   - **[`neurosymbolic-ai/symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** — Execute `Datalog`, `Prolog`, `ASP` (`Clingo`), `SMT` (`Z3`), `OWL`/`ELK`, `Drools`, and `AGM` belief revision over symbolized ontology graphs.

---

## 1. Master Industry Ontology & Schema Matrix

| Industry / Layer | Flagship Ontologies & Standards | Formalism | Key Deterministic AI Capability | Dossier |
| :--- | :--- | :--- | :--- | :--- |
| **🏥 Clinical & Pharmacology** | **`SNOMED CT`**, **`WHO ATC`**, **`ICD-11`**, **`LOINC`**, **`RxNorm`**, **`UMLS`** | `OWL 2 EL` & Axial | Drug-class contraindications (`C09A` + `C09C`), renal `eGFR` thresholds & `360k+` concept subsumption | [`snomed-ct-icd11-loinc-and-atc.md`](healthcare-and-life-sciences/snomed-ct-icd11-loinc-and-atc.md) |
| **🧬 EHR & Genomics** | **`HL7 FHIR R5 RDF`**, **`Gene Ontology (GO)`**, **`ChEBI`**, **`HPO`**, **`MONDO`** | `RDF` / `ShEx` / `OWL` | Closed-world `FHIR` EHR resource validation (`ShEx`) + `OBO Foundry` biological pathways | [`hl7-fhir-rdf-and-obo-foundry.md`](healthcare-and-life-sciences/hl7-fhir-rdf-and-obo-foundry.md) |
| **🏦 Banking, Finance & UBO** | **`EDM Council FIBO`**, **`GLEIF LEI`**, **`ISO 20022`**, **`XBRL`** | `OWL 2` / `SHACL` / `JSON-LD` | Transitive corporate ownership (`UBO`) sanctions checks, derivative contracts & GAAP/IFRS math | [`fibo-iso20022-and-xbrl.md`](finance-legal-and-compliance/fibo-iso20022-and-xbrl.md) |
| **⚖️ Legal, GDPR & EU AI Act** | **`W3C DPV` (`EU-AIAct` & `GDPR`)**, **`OASIS LegalRuleML`**, **`LKIF-Core`** | `OWL` / `SHACL` / Defeasible | Automated EU AI Act risk gating, GDPR Art. 6/9 legal-basis checks & *lex specialis* exceptions | [`lkif-legalruleml-and-w3c-dpv.md`](finance-legal-and-compliance/lkif-legalruleml-and-w3c-dpv.md) |
| **🏭 Manufacturing & Twins** | **`IDTA AAS` (`IEC 63278`)**, **`ISA-95`**, **`OPC UA`**, **`ECLASS`** | `RDF` / `SHACL` / `Nodeset` | Digital Product Passports (`DPP`), CNC/robot `OPC UA` discovery & ERP-to-MES (`ISA-95`) routing | [`isa95-opcua-eclass-and-aas.md`](manufacturing-iot-and-energy/isa95-opcua-eclass-and-aas.md) |
| **⚡ Smart Buildings, IoT & Grid** | **`Brick Schema`**, **`W3C SOSA/SSN`**, **`ETSI SAREF`**, **`IEC CIM`** | `OWL 2` + `SHACL` Rules | Data-center cooling & HVAC fault rules (`Brick`), IoT sensor provenance & `ENTSO-E` power-grid topology | [`brick-saref-and-ssn-iot.md`](manufacturing-iot-and-energy/brick-saref-and-ssn-iot.md) |
| **🌐 Web, Catalogs & Supply Chain** | **`Schema.org` (`W3C JSON-LD`)**, **`GS1 Web Vocab`**, **`W3C DCAT v3`** | `JSON-LD 1.1` / `RDFS` | Universal entity/relation graphs grounded via [`json-ld-markdown`](https://github.com/iunera/json-ld-markdown) & [`gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) | [`schema-org-json-ld-and-gs1.md`](web-commerce-and-provenance/schema-org-json-ld-and-gs1.md) |
| **🧭 Provenance, Units & Upper** | **`W3C PROV-O`**, **`QUDT`**, **`BFO 2020` (`ISO 21838-2`)**, **`DOLCE`**, **`Wikidata`** | `OWL 2` / `JSON-LD` | EU AI Act Art. 12 `Entity-Activity-Agent` audit trails, dimensional unit safety (`QUDT`) & upper alignment | [`w3c-prov-o-and-upper-ontologies-bfo-dolce.md`](web-commerce-and-provenance/w3c-prov-o-and-upper-ontologies-bfo-dolce.md) |
| **🛠️ Shapes & Polyglot Tooling** | **`W3C SHACL`**, **`LinkML`**, **`Protégé`**, **`OBO ROBOT`**, **`Oxigraph`** | `SHACL` / `YAML` $\to$ `Pydantic` | Single-source `LinkML` YAML compiling to `Pydantic` + `SQL` + `OWL` + closed-world `SHACL` gates | [`shacl-linkml-and-ontology-engineering.md`](validation-and-modeling/shacl-linkml-and-ontology-engineering.md) |
| **🤖 Auto-Ontology & Induction** | **`NVIDIA Auto Ontology`**, **`OntoLearner` (`LLMs4OL`)**, **`OntoGPT`**, **`DeepOnto`**, **`OAK`**, **`Owlready2`**, **`GraphRAG-SDK`** | `SQL` / Docs $\to$ Certified `OWL` / `MCP` | Crawl DB catalogs & prose offline, draft semantic join layers, certify with `SHACL`/`ROBOT`, and serve read-only via MCP | [`auto-ontology-and-ontology-learning-frameworks.md`](validation-and-modeling/auto-ontology-and-ontology-learning-frameworks.md) |

---

## 2. Quickstart: Run the Zero-Dependency `JSON-LD` + `SHACL` + `WHO ATC` Demo

```bash
python3 examples/validate_jsonld_shacl_and_prov_demo.py
```

---

## 3. Complete Index of Repository Subdirectories & Files

### `healthcare-and-life-sciences/`
- **[`healthcare-and-life-sciences/snomed-ct-icd11-loinc-and-atc.md`](healthcare-and-life-sciences/snomed-ct-icd11-loinc-and-atc.md)** — `SNOMED CT`, `WHO ATC`, `ICD-11`, `LOINC`, `RxNorm` & `UMLS` grounding and subsumption patterns.
- **[`healthcare-and-life-sciences/hl7-fhir-rdf-and-obo-foundry.md`](healthcare-and-life-sciences/hl7-fhir-rdf-and-obo-foundry.md)** — `HL7 FHIR R5` `RDF`/`ShEx` validation and `OBO Foundry` (`Gene Ontology`, `ChEBI`, `HPO`, `MONDO`).

### `finance-legal-and-compliance/`
- **[`finance-legal-and-compliance/fibo-iso20022-and-xbrl.md`](finance-legal-and-compliance/fibo-iso20022-and-xbrl.md)** — `EDM Council FIBO`, `GLEIF LEI` corporate ownership graphs, `ISO 20022` & `XBRL`.
- **[`finance-legal-and-compliance/lkif-legalruleml-and-w3c-dpv.md`](finance-legal-and-compliance/lkif-legalruleml-and-w3c-dpv.md)** — `W3C DPV` (`GDPR` & `EU AI Act` extensions), `OASIS LegalRuleML`, `Akoma Ntoso` & `LKIF-Core`.

### `manufacturing-iot-and-energy/`
- **[`manufacturing-iot-and-energy/isa95-opcua-eclass-and-aas.md`](manufacturing-iot-and-energy/isa95-opcua-eclass-and-aas.md)** — `IDTA Asset Administration Shell (AAS)`, `ISA-95`, `OPC UA` & `ECLASS`.
- **[`manufacturing-iot-and-energy/brick-saref-and-ssn-iot.md`](manufacturing-iot-and-energy/brick-saref-and-ssn-iot.md)** — `Brick Schema`, `W3C SOSA/SSN`, `ETSI SAREF` & `IEC 61970 CIM` power-grid topology.

### `web-commerce-and-provenance/`
- **[`web-commerce-and-provenance/schema-org-json-ld-and-gs1.md`](web-commerce-and-provenance/schema-org-json-ld-and-gs1.md)** — `Schema.org`, `W3C JSON-LD 1.1`, `GS1 Web Vocabulary`, `W3C DCAT v3`, [`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown) & [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor).
- **[`web-commerce-and-provenance/w3c-prov-o-and-upper-ontologies-bfo-dolce.md`](web-commerce-and-provenance/w3c-prov-o-and-upper-ontologies-bfo-dolce.md)** — `W3C PROV-O` agent audit trails, `QUDT` unit safety, `BFO 2020` (`ISO/IEC 21838-2`), `DOLCE` & `Wikidata`.

### `validation-and-modeling/`
- **[`validation-and-modeling/shacl-linkml-and-ontology-engineering.md`](validation-and-modeling/shacl-linkml-and-ontology-engineering.md)** — `W3C SHACL` closed-world validation vs. `OWL` open-world inference, `LinkML` YAML compilation, `Protégé`, `ROBOT` & `Oxigraph`.
- **[`validation-and-modeling/auto-ontology-and-ontology-learning-frameworks.md`](validation-and-modeling/auto-ontology-and-ontology-learning-frameworks.md)** — `NVIDIA Auto Ontology` (`NVIDIA/auto-ontology`), `OntoLearner` & `LLMs4OL`, `Monarch OntoGPT` (`SPIRES`), `Oxford DeepOnto` (`BERTMap`), `OAK`, `Owlready2`, `Neo4j SchemaFromTextExtractor` & `FalkorDB GraphRAG-SDK`.

### `examples/` & `data/`
- **[`examples/validate_jsonld_shacl_and_prov_demo.py`](examples/validate_jsonld_shacl_and_prov_demo.py)** — Zero-dependency Python 3.10+ blueprint combining `WHO ATC` subsumption, `SHACL` closed-world constraints, and `PROV-O` `JSON-LD`.
- **[`data/domain-ontologies-catalog.csv`](data/domain-ontologies-catalog.csv)** — Machine-readable catalog of `30` standard ontologies, validation engines, and automated ontology learning frameworks.
- **[`CONTRIBUTING.md`](CONTRIBUTING.md)** · **[`CITATION.cff`](CITATION.cff)** · **[`LICENSE`](LICENSE)** (`CC BY 4.0` docs/data · `MIT` code).

---

## Complete `neurosymbolic-ai` 6-Repository Stack
1. **[`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)** — Neural-to-symbolic grounding, `GLiNER` `INT8`, `json-ld-markdown`, `Docling` & grammar decoders.
2. **[`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** — `Schema.org` `JSON-LD`, `SNOMED CT`, `FIBO`, `W3C DPV`, `Brick`, `PROV-O` & `SHACL` shapes.
3. **[`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** — `Datalog`, `Prolog`, `ASP` (`Clingo`), `SMT` (`Z3`), `Drools`, `E-Graphs`, `PDDL`, `Lean 4` & `AGM`.
4. **[`frameworks-and-architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)** — `Scallop`, `DeepProbLog`, `LTNtorch`, `Synalinks`, `AlphaGeometry2`, `LLM-Modulo` & `LangChain` contrast.
5. **[`reasoning-datasets-and-benchmarks`](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks)** — `28` evaluation suites (`ARC-AGI`, `BFCL V4`, `FOLIO`, `AGM-Bench`, `GSM-Symbolic`, `PlanBench`).
6. **[`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)** — MCP poisoning scanners, microVM/Wasm sandboxes, safe `Text-to-SQL` & symbolic pre-execution airlocks.

---

## Selected Standards & Literature on Formal Ontologies & Schema Validation

- **[W3C Shapes Constraint Language (SHACL) Recommendation](https://www.w3.org/TR/shacl/)** — Closed-world graph constraint validation over RDF and JSON-LD instance data.
- **[W3C OWL 2 Web Ontology Language Document Overview](https://www.w3.org/TR/owl2-overview/)** — Description-logic foundations (`SROIQ(D)`) for open-world taxonomic subsumption and consistency checking.
- **[ISO/IEC 21838-2 — Basic Formal Ontology (BFO 2020)](https://basic-formal-ontology.org/)** — Top-level realist ontology anchoring industrial (`IOF`), biomedical (`OBO`), and defense domain models.
- **[Automated Ontology Induction & Neuro-Symbolic Semantic Layers](https://www.iunera.com/kraken/neuro-symbolic-ai/nvidia-auto-ontology-and-ypipe-neuro-symbolic-ai/)** — Comparing LLM-assisted TBox induction (`auto-ontology`) with deterministic runtime ABox constraint enforcement.
- **[Foundations of Symbolic AI: Taxonomies, Knowledge Graphs & Formal Semantics](https://www.iunera.com/kraken/neuro-symbolic-ai/what-is-symbolic-ai/)** — Primer on TBox/ABox separation, Horn rules, and decidable schema verification in enterprise systems.
- **[Ontology-Grounded Neuro-Symbolic Workflow Platform (YPipe)](https://ypipe.com/)** — Enforcing typed domain schemas, hierarchical registries, and symbolic pre/post-conditions on local AI agents.
