# Smart Buildings, Sensor & Power-Grid Ontologies: `Brick Schema`, `SAREF`, `W3C SOSA/SSN`, and `IEC CIM`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Physical cyber-physical infrastructure—HVAC chillers, data-center cooling loops, solar microgrids, and high-voltage substations—exposes cryptic point labels (`AHU_02_SAT_SP`). Grounding telemetry in formal graph ontologies allows portable diagnostic and optimization rules to run across thousands of sites without rewriting queries per vendor.

---

## Flagship Physical & Energy Ontologies

1. **[Brick Schema (`BrickOntology`)](https://brickschema.org/)** (`BSD-3`, [`BrickSchema/Brick`](https://github.com/BrickSchema/Brick)):
   - Modern **`OWL 2` + `W3C SHACL`** ontology for commercial buildings, data centers, and HVAC/lighting/metering equipment (`Equipment`, `Point`, `Location`, `Measurable` + `QUDT` physical units). Uses `SHACL` inference and validation rules as first-class citizens!
2. **[W3C / OGC `SOSA` & `SSN` (Semantic Sensor Network)](https://www.w3.org/TR/vocab-ssn/):**
   - Lightweight core (`SOSA`: `Sensor`, `Observation`, `Sample`, `FeatureOfInterest`, `Actuator`) + expressive `OWL` axioms (`SSN`) for IoT, satellite earth observation, and laboratory telemetry.
3. **[ETSI `SAREF` (Smart Applications REFerence Ontology)](https://saref.etsi.org/):**
   - European telecommunications standard modularized across energy (`SAREF4ENER`), smart cities (`SAREF4CITY`), agriculture (`SAREF4AGRI`), and manufacturing (`SAREF4INMA`).
4. **[IEC 61970 / 61968 Common Information Model (`CIM`)](https://cimug.ucaiug.org/)** & **[Open Energy Ontology (`OEO`)](https://github.com/OpenEnergyPlatform/ontology):**
   - Standard transmission/distribution power-grid topology (`RDF/XML` & `OWL`) used by European `ENTSO-E` (`CGMES`) and utility control centers.
