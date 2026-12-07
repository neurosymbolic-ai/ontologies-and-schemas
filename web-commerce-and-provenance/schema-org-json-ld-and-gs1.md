# `Schema.org`, `W3C JSON-LD 1.1`, `MLCommons Croissant`, `GS1`, `DCAT v3` & `GeoSPARQL`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 `43`-Entry Catalog CSV](../data/domain-ontologies-catalog.csv) · [🏢 `Startups, Companies & Labs`](../ecosystem-and-adopters/companies-startups-and-institutions.md) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Schema.org](https://schema.org/)** (`800+` types, `1,450+` properties, [`schemaorg/schemaorg`](https://github.com/schemaorg/schemaorg)) serialized in **[W3C JSON-LD 1.1](https://www.w3.org/TR/json-ld11/)** is the most widely deployed ontology on Earth—understood natively by search engines, developer APIs, e-commerce catalogs, ML dataset hubs, and neuro-symbolic RAG indexes.

---

## 1. End-to-End `Schema.org` `JSON-LD` Grounding Pipeline

1. **Static Markdown Metadata Formatting (`Schema.org` `JSON-LD` for Docs & SEO):**
   - For authored Markdown files with YAML frontmatter and headings, static JS/Node.js utilities (such as [`@iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown), Fair-Code—a deterministic document/SEO metadata formatter rather than an AI symbolizer) emit `Article`, `FAQPage`, or `SoftwareApplication` `JSON-LD` envelopes.
2. **Single-Pass Prose → `Schema.org` `JSON-LD` ([`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)):**
   - Open-weight `Apache-2.0` `INT8 ONNX` symbolizer ([Live Space](https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space)) mapping raw sentences onto `Schema.org` classes and directional relations in `~22.0 ms/doc` on CPU with exact character-offset slicing (see [`neurosymbolic-ai/symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)).
3. **Closed-World `SHACL` Validation:**
   - Validates emitted `@graph` payloads prior to storage or tool invocation ([`../examples/validate_jsonld_shacl_and_prov_demo.py`](../examples/validate_jsonld_shacl_and_prov_demo.py)).

---

## 2. ML Dataset, Supply-Chain & Geospatial Extensions

- **[MLCommons `Croissant`](https://github.com/mlcommons/croissant)** (`Apache-2.0`): `JSON-LD` metadata vocabulary built on `Schema.org` (`sc:Dataset`) + `W3C DCAT` defining `RecordSet` columns, file distributions, splits, and licensing across **Hugging Face, Kaggle, OpenML, and Google Dataset Search**.
- **[GS1 Web Vocabulary](https://www.gs1.org/voc/)** (`Apache-2.0`): Extends `Schema.org` for global `GTIN` products, logistics batches, allergens, and `EPCIS 2.0` `JSON-LD` supply-chain traceability events.
- **[W3C `DCAT` v3](https://www.w3.org/TR/vocab-dcat-3/):** Standard ontology for national open-data portals (`data.europa.eu`, `data.gov`) and enterprise data catalogs.
- **[OGC `GeoSPARQL 1.1`](https://opengeospatial.github.io/ogc-geosparql/) & [Overture Maps (`GERS`)](https://overturemaps.org/):** Standardized `WKT`/`GeoJSON` RDF geometry literals, topological predicates (`geof:sfWithin`, `geof:sfIntersects`), and Linux Foundation **Global Entity Reference System (`GERS`)** place/building/road IDs.
