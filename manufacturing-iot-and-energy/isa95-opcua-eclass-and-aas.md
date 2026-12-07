# Industrial Manufacturing & Digital Twin Ontologies: `IDTA AAS`, `IOF Core`, `ISA-95`, `OPC UA` & `ECLASS`

[← `Ontologies & Schemas` Master README](../README.md) · [📊 `43`-Entry Catalog CSV](../data/domain-ontologies-catalog.csv) · [🏢 `Startups, Companies & Labs`](../ecosystem-and-adopters/companies-startups-and-institutions.md) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

On factory floors and in precision mechanical engineering (*Industrie 4.0*), geometric tolerances, PLC safety interlocks, and bill-of-materials (`BOM`) hierarchies leave zero room for probabilistic drift.

---

## Core Industrial Ontologies & Information Models

| Standard / Ontology | Steward & Country | Formalism | Primary Industrial AI Role | Reference |
| :--- | :--- | :--- | :--- | :--- |
| **[IDTA Asset Administration Shell (`AAS` — IEC 63278)](https://industrialdigitaltwin.org/)** | Industrial Digital Twin Association ([🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)) & IEC | `RDF/OWL` (`SHACL` validated), `JSON` & `XML` | Interoperable digital twin & EU Digital Product Passport (`DPP`) submodels (`Nameplate`, `CarbonFootprint`, `TechnicalData`, `BOM`) | [`admin-shell-io/aas-specs-metamodel`](https://github.com/admin-shell-io/aas-specs-metamodel) |
| **[Industrial Ontologies Foundry (`IOF Core`)](https://github.com/iofoundry/ontology)** | OAGi / NIST IOF ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) & Global) | `OWL 2` + First-Order Logic (anchored under `BFO 2020`) | Open `MIT`-licensed mid-level manufacturing, maintenance, production-planning, and supply-chain ontologies | [`iofoundry/ontology`](https://github.com/iofoundry/ontology) |
| **[IEC 62264 / `ISA-95`](https://www.isa.org/standards-and-publications/isa-standards-committees/isa95)** | ISA / IEC / MESA (`B2MML`) | Hierarchical object / XML / OWL models | Bridging ERP (`Level 4`) with MES (`Level 3`): `Equipment`, `Material`, `Personnel`, `ProcessSegment` & `ProductionSchedule` | https://www.mesa.org/ |
| **[OPC UA NodeSet & Companion Specs](https://opcfoundation.org/)** | OPC Foundation ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) / [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md) VDMA) | Typed directed graph (`UA Nodeset XML` / `OWL`; `Robotics`, `MachineVision`, `PackML`) | Machine-to-machine semantic discovery and typed telemetry across CNC machines, PLCs, and industrial robots | [`OPCFoundation/UA-Nodeset`](https://github.com/OPCFoundation/UA-Nodeset) |
| **[ECLASS](https://eclass.eu/) & [ISO 15926](https://rds.posccaesar.org/)** | ECLASS e.V. ([🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)) & POSC Caesar ([🇳🇴 Norway](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/no-norway.md)) | IRDI-identified product classes, properties & units (`OWL`) | Cross-supplier procurement, spare-parts matching, and process-plant lifecycle engineering | https://eclass.eu/ |
