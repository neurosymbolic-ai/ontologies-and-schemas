# `Schema.org`, `W3C JSON-LD 1.1`, `GS1 Web Vocabulary`, and `W3C DCAT`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Schema.org](https://schema.org/)** (`800+` types, `1,450+` properties, [`schemaorg/schemaorg`](https://github.com/schemaorg/schemaorg)) serialized in **[W3C JSON-LD 1.1](https://www.w3.org/TR/json-ld11/)** is the most widely deployed ontology on Earth—understood natively by search engines, developer APIs, e-commerce catalogs, knowledge graphs, and local RAG / `NLWeb` indexes.

---

## 1. End-to-End `Schema.org` `JSON-LD` Grounding Pipeline (Zero-LLM CPU Architecture)

Because `JSON-LD` is standard idiomatic JSON augmented with an `@context` mapping keys to global IRIs, software teams get **full RDF/SPARQL/SHACL graph semantics** without abandoning standard JSON tooling:

1. **Static Markdown Metadata Formatting (`Schema.org` `JSON-LD` for SEO / RAG):**
   - For already-authored Markdown docs with YAML frontmatter and section headers, static JavaScript/Node.js utilities (such as [`@iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown), Fair-Code—a deterministic document/SEO metadata formatter rather than an AI symbolizer) emit `Article`, `FAQPage`, or `SoftwareApplication` `JSON-LD` envelopes.
2. **Single-Pass Prose $\rightarrow$ `Schema.org` `JSON-LD` ([`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)):**
   - Fine-tuned `INT8 ONNX` symbolizer (`283 MB` base / `655 MB` large; [Live Space](https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space)) that maps unstructured English sentences directly onto `Schema.org` classes (`Person`, `Organization`, `Product`, `SoftwareApplication`, `Place`, `Event`, `MonetaryAmount`, `Drug`, `MedicalCondition`) and directional properties (`founder`, `worksFor`, `location`, `manufacturer`, `price`, `author`, `memberOf`, `contraindication`) in **`22.0 ms/doc`** on CPU (`0%` substring mutation).
3. **Closed-World Validation (`SHACL` / `JSON Schema`):**
   - Validates emitted `@graph` nodes before indexing into vector+SQL/RDF knowledge stores (demonstrated in [`../examples/validate_jsonld_shacl_and_prov_demo.py`](../examples/validate_jsonld_shacl_and_prov_demo.py)).

---

## 2. Companion Web, Catalog & Supply-Chain Vocabularies
- **[GS1 Web Vocabulary](https://www.gs1.org/voc/)** (`Apache-2.0` / Open): Extends `Schema.org` for global barcoded products (`GTIN`), logistics batches, allergens, sustainability claims, and `EPCIS 2.0` (`JSON-LD`) supply-chain traceability events.
- **[W3C `DCAT` v3 (Data Catalog Vocabulary)](https://www.w3.org/TR/vocab-dcat-3/):** Standard metadata ontology for open-data portals (`data.europa.eu`, `data.gov`), ML training dataset catalogs (`Croissant` builds on `Schema.org` + `DCAT`), and data-sovereignty registries.
