# Contributing to `neurosymbolic-ai/ontologies-and-schemas`

> 🤖 **Deep AI Research Synthesis — Pull Requests for Corrections & Additions Welcome!**
> This directory (`43` ontologies, open knowledge graphs, and schema frameworks + `20` startups, companies, and research institutions) was compiled and cross-checked with **Deep AI Research** against official standards bodies, primary papers, and live GitHub repositories. **Pull Requests for factual corrections, missing domain ontologies, updated W3C/ISO specifications, or additional startups and academic labs are warmly welcomed!**

## How to Add an Ontology, Schema Tool, or Ecosystem Organization

1. **Verify Live URL & License:** Confirm the official specification or GitHub repository returns HTTP `200` and specify its exact license (`CC0-1.0`, `CC-BY-4.0`, `MIT`, `Apache-2.0`, `W3C Royalty-Free`, etc.).
2. **State World Assumption & Formalism Clearly:** Note whether the artifact operates under the **Open-World Assumption (`OWA`, e.g., `OWL 2 EL/DL`)** or **Closed-World Assumption (`CWA`, e.g., `W3C SHACL`, `ShEx`, `LinkML`, `CUE`, `JSON Schema`)**.
3. **Avoid `&` or `\&` Inside Markdown `$...$` / `$$...$$` Math:** GitHub's Markdown parser unescapes `\&` to `&` before MathJax runs, causing `Misplaced '&'` errors—always write `\text{ and }` inside math blocks.
4. **Update Synchronized Files:** Update [`data/domain-ontologies-catalog.csv`](data/domain-ontologies-catalog.csv) (or [`data/ontology-companies-and-institutions.csv`](data/ontology-companies-and-institutions.csv)), [`README.md`](README.md), and the relevant subdirectory dossier.
