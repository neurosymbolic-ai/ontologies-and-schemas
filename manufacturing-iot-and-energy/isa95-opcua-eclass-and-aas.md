# Industrial Manufacturing & Digital Twin Ontologies: `ISA-95`, `OPC UA`, `AAS`, and `ECLASS`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 Ontology Catalog CSV](../data/domain-ontologies-catalog.csv) · [🔎 `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

On factory floors and in precision mechanical engineering (*Industrie 4.0*), geometric tolerances, PLC safety interlocks, and bill-of-materials (`BOM`) hierarchies leave zero room for probabilistic drift.

---

## Core Industrial Ontologies & Information Models

| Standard | Steward | Formalism | Primary Industrial AI Role | Reference |
| :--- | :--- | :--- | :--- | :--- |
| **[IDTA Asset Administration Shell (`AAS` — IEC 63278)](https://industrialdigitaltwin.org/)** | Industrial Digital Twin Association | `JSON`, `XML`, **`RDF/OWL` (`SHACL` validated)** | Standardized interoperable digital twin & EU Digital Product Passport (`DPP`) submodels (`Nameplate`, `CarbonFootprint`, `TechnicalData`) | [`admin-shell-io/aas-specs`](https://github.com/admin-shell-io/aas-specs-metamodel) |
| **[IEC 62264 / `ISA-95`](https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa95)** | ISA / IEC (`B2MML`) | Hierarchical object/XML/OWL models | Bridging ERP (`Level 4`) with MES (`Level 3`): `Equipment`, `Material`, `Personnel`, `ProcessSegment`, and `ProductionSchedule` | https://www.mesa.org/ |
| **[OPC UA NodeSet & Companion Specs](https://opcfoundation.org/)** | OPC Foundation | Typed directed graph (`UA Nodeset XML` / `OWL` mapping; `Robotics`, `MachineVision`, `PackML`) | Machine-to-machine semantic discovery and typed telemetry across CNC machines, PLCs, and industrial robots | [`OPCFoundation/UA-Nodeset`](https://github.com/OPCFoundation/UA-Nodeset) |
| **[ECLASS](https://eclass.eu/) & [ISO 15926 (`Industrial Data`)](https://rds.posccaesar.org/)** | ECLASS e.V. / POSC Caesar | IRDI-identified product classes, properties & units (`OWL` / `Asset` dictionaries) | Cross-supplier procurement, spare-parts matching, and process-plant lifecycle engineering | https://eclass.eu/ |
