#!/usr/bin/env python3
"""
Ontologies, SHACL Validation & W3C PROV-O Demo (Python 3.10+ Stdlib Only)
=========================================================================
Demonstrates why Neuro-Symbolic AI pairs:
  1. Taxonomic Ontology Subsumption (`rdfs:subClassOf` / WHO ATC hierarchy)
  2. Closed-World `SHACL`-style Shape Validation (catching missing fields & illegal ranges
     that Open-World OWL alone would treat as merely "unknown")
  3. W3C `PROV-O` + `Schema.org` `JSON-LD` Provenance Audit Graphs
"""
from __future__ import annotations

import json
from dataclasses import dataclass

# 1. Mini WHO ATC / Clinical Subsumption Ontology (child -> parent)
SUBCLASS_OF: dict[str, str] = {
    "atc:A10BA02_Metformin": "atc:A10BA_Biguanides",
    "atc:A10BA_Biguanides": "atc:A10_DiabetesDrugs",
    "atc:C09AA03_Lisinopril": "atc:C09A_ACE_Inhibitors",
    "atc:C09CA01_Losartan": "atc:C09C_ARBs",
    "atc:C09A_ACE_Inhibitors": "schema:Drug",
    "atc:C09C_ARBs": "schema:Drug",
    "atc:A10_DiabetesDrugs": "schema:Drug",
}


def ancestors(concept: str) -> set[str]:
    seen: set[str] = {concept}
    curr = concept
    while curr in SUBCLASS_OF:
        curr = SUBCLASS_OF[curr]
        if curr in seen:
            break
        seen.add(curr)
    return seen


def is_subclass_of(child: str, target_parent: str) -> bool:
    return target_parent in ancestors(child)


# 2. Closed-World SHACL-Style NodeShape Validator over JSON-LD
@dataclass(frozen=True)
class PropertyShape:
    path: str
    min_count: int = 1
    datatype: type | None = None
    min_inclusive: float | None = None
    max_inclusive: float | None = None


PRESCRIPTION_SHAPE: tuple[PropertyShape, ...] = (
    PropertyShape("schema:drugClass", min_count=1, datatype=str),
    PropertyShape("schema:dailyDoseMg", min_count=1, datatype=(int, float), min_inclusive=0.01, max_inclusive=2000.0),
    PropertyShape("clinical:patientEgfrMlMin", min_count=1, datatype=(int, float), min_inclusive=0.0, max_inclusive=200.0),
    PropertyShape("prov:wasDerivedFrom", min_count=1, datatype=str),
)


def validate_shacl_and_ontology_rules(node: dict) -> list[str]:
    violations: list[str] = []
    # A) Closed-world structural & range checks (SHACL)
    for sh in PRESCRIPTION_SHAPE:
        if sh.path not in node or node[sh.path] is None:
            if sh.min_count >= 1:
                violations.append(f"SHACL sh:minCount violation: missing required property '{sh.path}'")
            continue
        val = node[sh.path]
        if sh.datatype and not isinstance(val, sh.datatype):
            violations.append(f"SHACL sh:datatype violation on '{sh.path}': got {type(val).__name__}")
            continue
        if isinstance(val, (int, float)):
            if sh.min_inclusive is not None and val < sh.min_inclusive:
                violations.append(f"SHACL sh:minInclusive violation: {sh.path}={val} < {sh.min_inclusive}")
            if sh.max_inclusive is not None and val > sh.max_inclusive:
                violations.append(f"SHACL sh:maxInclusive violation: {sh.path}={val} > {sh.max_inclusive}")

    # B) Ontology hierarchy + semantic contraindication axioms (OWL EL + Datalog/SHACL-SPARQL)
    drug = str(node.get("schema:drugClass", ""))
    egfr = node.get("clinical:patientEgfrMlMin")
    concomitant = [str(c) for c in node.get("clinical:concomitantDrugs", [])]

    if drug and not is_subclass_of(drug, "schema:Drug"):
        violations.append(f"Ontology grounding error: '{drug}' is not a subclass of schema:Drug")

    if is_subclass_of(drug, "atc:A10BA_Biguanides") and isinstance(egfr, (int, float)) and egfr < 30.0:
        violations.append(f"ONTOLOGY CONTRAINDICATION: {drug} (subclass of Biguanides) forbidden at eGFR={egfr} < 30")

    if is_subclass_of(drug, "atc:C09A_ACE_Inhibitors") and any(is_subclass_of(c, "atc:C09C_ARBs") for c in concomitant):
        violations.append("ONTOLOGY CONTRAINDICATION: Dual RAAS blockade (C09A ACEi + C09C ARB) prohibited")

    return violations


if __name__ == "__main__":
    bad_order = {
        "@context": {
            "schema": "https://schema.org/",
            "prov": "http://www.w3.org/ns/prov#",
            "atc": "http://www.whocc.no/atc/",
            "clinical": "https://example.org/clinical#",
        },
        "@id": "urn:order:901",
        "@type": ["schema:MedicalTherapy", "prov:Entity"],
        "schema:drugClass": "atc:A10BA02_Metformin",
        "schema:dailyDoseMg": 2550.0,  # Exceeds 2000 mg max_inclusive!
        "clinical:patientEgfrMlMin": 24.0,  # Triggers Biguanide renal contraindication!
        # Missing prov:wasDerivedFrom -> caught by Closed-World SHACL minCount!
    }
    errs = validate_shacl_and_ontology_rules(bad_order)
    assert len(errs) == 3, f"Expected 3 violations, got {errs}"
    print("[PASS] Blocked unsafe order with 3 deterministic SHACL + Ontology violations:")
    for e in errs:
        print("  -", e)

    valid_order = {
        "@context": bad_order["@context"],
        "@id": "urn:order:902",
        "@type": ["schema:MedicalTherapy", "prov:Entity"],
        "schema:drugClass": "atc:A10BA02_Metformin",
        "schema:dailyDoseMg": 1000.0,
        "clinical:patientEgfrMlMin": 68.0,
        "prov:wasDerivedFrom": "urn:ehr:note:2026-12-07#char=10..53",
    }
    assert validate_shacl_and_ontology_rules(valid_order) == []
    print("[PASS] Certified valid Schema.org + W3C PROV-O JSON-LD payload:")
    print(json.dumps(valid_order, indent=2))
