"""
CHENQO PharmaRisk Intelligence
Stage 09C - Architecture Documentation Generator

Purpose:
    Validate Mermaid source files and generate consolidated
    GitHub-compatible architecture documentation.

Author: Cheki Wangchuk
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

DIAGRAM_DIR = ROOT / "assets" / "diagrams"

OUTPUT_FILE = ROOT / "documentation" / "ARCHITECTURE.md"


DIAGRAMS = [
    (
        "01_system_architecture.mmd",
        "System Architecture",
        "The overall platform architecture integrates synthetic "
        "data generation, data engineering, analytical engines, "
        "interactive dashboards and strategic decision support."
    ),
    (
        "02_entity_relationship.mmd",
        "Entity Relationship Diagram",
        "The relational data model consists of six business "
        "entities, 67 attributes, 16,092 records and nine "
        "validated logical relationships."
    ),
    (
        "03_data_pipeline.mmd",
        "Analytical Data Pipeline",
        "The reproducible analytical pipeline connects source "
        "generation, database construction, risk assessment, "
        "simulation, predictive modelling and validation."
    ),
    (
        "04_risk_engine.mmd",
        "Mathematical Risk Engine",
        "The Pharmaceutical Supply Chain Vulnerability Index "
        "(PSCVI) combines normalized supplier and product "
        "risk dimensions using weighted mathematical models."
    ),
    (
        "05_disruption_simulation.mmd",
        "Disruption Simulation and Financial Impact",
        "The simulation engine evaluates six disruption scenarios "
        "and four mitigation strategies, measuring operational "
        "shortages, fulfilment and economic impact."
    ),
    (
        "06_machine_learning.mmd",
        "Predictive Machine Learning Architecture",
        "The predictive workflow incorporates chronological "
        "partitioning, outcome-availability filtering, "
        "preprocessing, model selection, held-out evaluation "
        "and permutation feature importance."
    ),
    (
        "07_decision_intelligence.mmd",
        "Financial and Strategic Decision Intelligence",
        "The decision framework combines normalized economic "
        "and supply continuity criteria with configurable "
        "management preferences to rank response strategies."
    ),
    (
        "08_validation_framework.mmd",
        "Quality Assurance and Independent Validation",
        "The validation framework combines pipeline controls, "
        "independent software tests, integration testing "
        "and release-readiness assessment."
    ),
]


def validate_diagrams():

    print("\n" + "=" * 70)
    print("MERMAID SOURCE FILE VALIDATION")
    print("=" * 70)

    validated = []
    errors = []

    for filename, title, description in DIAGRAMS:

        path = DIAGRAM_DIR / filename

        if not path.is_file():
            errors.append(f"Missing file: {filename}")
            print(f"FAIL | {filename} | Missing file")
            continue

        # utf-8-sig supports PowerShell-generated UTF-8 BOM.
        content = path.read_text(
            encoding="utf-8-sig"
        ).strip()

        if not content:
            errors.append(f"Empty file: {filename}")
            print(f"FAIL | {filename} | Empty file")
            continue

        if not content.startswith(
            ("flowchart ", "erDiagram")
        ):
            errors.append(
                f"Unexpected Mermaid declaration: {filename}"
            )
            print(f"FAIL | {filename} | Invalid declaration")
            continue

        if "```" in content:
            errors.append(
                f"Markdown fences found: {filename}"
            )
            print(f"FAIL | {filename} | Unexpected fences")
            continue

        validated.append(
            {
                "filename": filename,
                "title": title,
                "description": description,
                "content": content,
                "size": path.stat().st_size,
            }
        )

        print(
            f"PASS | {filename:<35} "
            f"| {path.stat().st_size:,} bytes"
        )

    if errors:

        print("\nVALIDATION ERRORS")

        for error in errors:
            print(f" - {error}")

        raise SystemExit(1)

    return validated


def generate_documentation(diagrams):

    sections = [
        "# CHENQO PharmaRisk Intelligence",
        "",
        "## Technical Architecture Documentation",
        "",
        "**Author:** Cheki Wangchuk",
        "",
        "**Project version:** 1.0.0",
        "",
        "**Classification:** Independent portfolio project",
        "",
        "**Data classification:** Synthetic demonstration data",
        "",
        "---",
        "",
        "## 1. Architecture Overview",
        "",
        "CHENQO PharmaRisk Intelligence is a modular pharmaceutical "
        "supply chain risk intelligence and decision-support platform.",
        "",
        "The platform integrates relational data engineering, "
        "mathematical risk assessment, disruption simulation, "
        "predictive machine learning, financial analytics and "
        "interactive business intelligence.",
        "",
        "Its architecture separates data preparation, analytical "
        "processing, presentation and validation to improve "
        "maintainability, reproducibility and transparency.",
        "",
        "## 2. Technical Specifications",
        "",
        "| Component | Specification |",
        "|---|---|",
        "| Programming language | Python |",
        "| Analytical database | DuckDB |",
        "| Query language | SQL |",
        "| Data processing | Pandas and NumPy |",
        "| Machine learning | Scikit-learn |",
        "| Dashboard framework | Streamlit |",
        "| Interactive visualization | Plotly |",
        "| Software testing | Pytest |",
        "| Architecture modelling | Mermaid |",
        "| Source datasets | 6 |",
        "| Business records | 16,092 |",
        "| Dataset attributes | 67 |",
        "| Analytical SQL views | 10 |",
        "| Dashboard modules | 6 |",
        "| Architecture diagrams | 8 |",
        "",
        "## 3. Architectural Design Principles",
        "",
        "- Modular separation of analytical responsibilities.",
        "- Reproducible data generation and processing.",
        "- Validated relational data relationships.",
        "- Transparent mathematical risk assessment.",
        "- Chronological predictive model evaluation.",
        "- Explicit operational and financial assumptions.",
        "- Configurable management decision preferences.",
        "- Automated analytical and software validation.",
        "- Human oversight of strategic recommendations.",
        "",
        "## 4. Architecture Diagrams",
        "",
    ]

    for index, diagram in enumerate(diagrams, start=1):

        sections.extend(
            [
                f"### 4.{index}. {diagram['title']}",
                "",
                diagram["description"],
                "",
                (
                    "[View Mermaid source]"
                    f"(../assets/diagrams/{diagram['filename']})"
                ),
                "",
                "```mermaid",
                diagram["content"],
                "```",
                "",
                "---",
                "",
            ]
        )

    sections.extend(
        [
            "## 5. Architectural Limitations",
            "",
            "- All business data are synthetic.",
            "- Logical foreign-key relationships are validated "
            "but are not database-enforced constraints.",
            "- Inventory records are generated independently "
            "of shipment receipts.",
            "- Risk weights are illustrative and have not been "
            "empirically calibrated.",
            "- Simulation results depend on assumed recovery "
            "factors, supply availability and mitigation costs.",
            "- Predictive models have modest discrimination "
            "and are not validated for operational forecasting.",
            "- Decision rankings depend on selected criteria "
            "and management preferences.",
            "- Final dashboard integration acceptance and "
            "Mermaid visual rendering require verification.",
            "",
            "## 6. Related Documentation",
            "",
            "- [Project README](../README.md)",
            "- [Analytical Methodology](METHODOLOGY.md)",
            "- [Data Dictionary](DATA_DICTIONARY.md)",
            "- [Machine Learning Model Card](MODEL_CARD.md)",
            "- [Validation Report](VALIDATION_REPORT.md)",
            "- [User Guide](USER_GUIDE.md)",
            "- [Project Limitations](LIMITATIONS.md)",
            "",
            "---",
            "",
            "**CHENQO PharmaRisk Intelligence**",
            "",
            "*Turning Data into Tomorrow*",
            "",
        ]
    )

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_FILE.write_text(
        "\n".join(sections),
        encoding="utf-8"
    )


def main():

    diagrams = validate_diagrams()

    generate_documentation(diagrams)

    print("\n" + "=" * 70)
    print("ARCHITECTURE DOCUMENTATION GENERATION COMPLETE")
    print("=" * 70)

    print(f"Expected diagrams       : {len(DIAGRAMS)}")
    print(f"Validated source files  : {len(diagrams)}")
    print(
        f"Total source size       : "
        f"{sum(d['size'] for d in diagrams):,} bytes"
    )
    print(f"Documentation generated : {OUTPUT_FILE.exists()}")
    print(
        f"Documentation size      : "
        f"{OUTPUT_FILE.stat().st_size:,} bytes"
    )
    print("Source validation       : PASS")
    print("Mermaid rendering       : Requires verification")
    print(f"Output file             : {OUTPUT_FILE}")
    print("=" * 70)


if __name__ == "__main__":
    main()