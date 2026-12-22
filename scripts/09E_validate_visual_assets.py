
"""
CHENQO PharmaRisk Intelligence
Stage 09E: Visual Asset Validation

Author: Cheki Wangchuk
Version: 1.0.0
"""

from pathlib import Path
from datetime import datetime
import hashlib
import csv
import json
import re

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]

SCREENSHOT_DIR = ROOT / "assets" / "screenshots"
DOCUMENTATION_DIR = ROOT / "documentation"
REPORT_DIR = ROOT / "reports" / "validation"

MIN_WIDTH = 1280
MIN_HEIGHT = 600

REQUIRED_SCREENSHOTS = [
    "01_executive_command_center.png",
    "02_global_risk_intelligence.png",
    "03_supplier_intelligence.png",
    "04_product_intelligence.png",
    "05_disruption_scenario.png",
    "06_predictive_intelligence.png",
    "07_financial_intelligence.png",
    "08_decision_strategy_matrix.png",
]

checks = []
image_details = []
image_hashes = {}


def add_check(category, control, passed, details=""):

    status = "PASS" if passed else "FAIL"

    checks.append({
        "category": category,
        "control": control,
        "status": status,
        "details": str(details),
    })

    print(f"[{status}] {control}")

    if details:
        print(f"       {details}")


def calculate_hash(path):

    digest = hashlib.sha256()

    with path.open("rb") as file:

        for block in iter(
            lambda: file.read(65536), b""
        ):
            digest.update(block)

    return digest.hexdigest()


def validate_screenshots():

    print("\nPHASE 1: SCREENSHOT VALIDATION")
    print("-" * 65)

    add_check(
        "Directory",
        "Screenshot directory exists",
        SCREENSHOT_DIR.is_dir(),
        SCREENSHOT_DIR,
    )

    for filename in REQUIRED_SCREENSHOTS:

        path = SCREENSHOT_DIR / filename

        print(f"\nChecking: {filename}")

        exists = path.is_file()

        add_check(
            "File",
            f"{filename}: exists",
            exists,
        )

        if not exists:
            continue

        size_bytes = path.stat().st_size

        add_check(
            "File",
            f"{filename}: non-empty",
            size_bytes > 0,
            f"{size_bytes:,} bytes",
        )

        try:

            with Image.open(path) as image:

                image.verify()

            with Image.open(path) as image:

                image.load()

                width, height = image.size
                image_format = image.format
                image_mode = image.mode

            add_check(
                "Image",
                f"{filename}: readable image",
                True,
            )

        except Exception as error:

            add_check(
                "Image",
                f"{filename}: readable image",
                False,
                error,
            )

            continue

        add_check(
            "Format",
            f"{filename}: PNG format",
            image_format == "PNG",
            image_format,
        )

        add_check(
            "Resolution",
            f"{filename}: minimum acceptance resolution",
            width >= MIN_WIDTH and height >= MIN_HEIGHT,
            f"{width} x {height}",
        )

        aspect_ratio = width / height

        add_check(
            "Layout",
            f"{filename}: landscape orientation",
            width > height,
            f"Aspect ratio: {aspect_ratio:.3f}",
        )

        file_hash = calculate_hash(path)

        duplicate_of = image_hashes.get(file_hash)

        add_check(
            "Uniqueness",
            f"{filename}: unique image",
            duplicate_of is None,
            (
                f"Duplicate of {duplicate_of}"
                if duplicate_of
                else "No identical file detected"
            ),
        )

        image_hashes[file_hash] = filename

        image_details.append({
            "filename": filename,
            "width": width,
            "height": height,
            "aspect_ratio": round(aspect_ratio, 4),
            "format": image_format,
            "mode": image_mode,
            "size_bytes": size_bytes,
            "size_kb": round(size_bytes / 1024, 2),
            "sha256": file_hash,
        })


def validate_markdown_references():

    print("\nPHASE 2: MARKDOWN IMAGE REFERENCES")
    print("-" * 65)

    documents = [ROOT / "README.md"]

    documents.extend(
        sorted(DOCUMENTATION_DIR.glob("*.md"))
    )

    image_pattern = re.compile(
        r'!\[[^\]]*\]\(\s*<?([^)\s>]+)>?[^)]*\)'
    )

    references_found = 0

    for document in documents:

        if not document.is_file():

            add_check(
                "Documentation",
                f"{document.name}: exists",
                False,
            )

            continue

        content = document.read_text(
            encoding="utf-8-sig"
        )

        references = image_pattern.findall(content)

        for reference in references:

            if reference.startswith((
                "https://",
                "http://",
                "data:",
            )):
                continue

            references_found += 1

            image_path = (
                document.parent / reference
            ).resolve()

            add_check(
                "Documentation",
                f"{document.name}: {reference}",
                image_path.is_file(),
            )

    add_check(
        "Documentation",
        "Local Markdown image references detected",
        references_found > 0,
        f"{references_found} references",
    )


def validate_screenshot_coverage():

    print("\nPHASE 3: SCREENSHOT COVERAGE")
    print("-" * 65)

    for document in [
        ROOT / "README.md",
        DOCUMENTATION_DIR / "USER_GUIDE.md",
    ]:

        if not document.is_file():

            add_check(
                "Coverage",
                f"{document.name}: available",
                False,
            )

            continue

        content = document.read_text(
            encoding="utf-8-sig"
        )

        for filename in REQUIRED_SCREENSHOTS:

            add_check(
                "Coverage",
                f"{document.name}: references {filename}",
                filename in content,
            )


def write_csv(path, rows, fieldnames):

    with path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(rows)


def generate_reports():

    run_id = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    archive = REPORT_DIR / f"Stage09E_{run_id}"

    archive.mkdir(
        parents=True,
        exist_ok=False,
    )

    passed = sum(
        row["status"] == "PASS"
        for row in checks
    )

    failed = sum(
        row["status"] == "FAIL"
        for row in checks
    )

    failed_controls = [
        row for row in checks
        if row["status"] == "FAIL"
    ]

    write_csv(
        archive / "visual_asset_validation.csv",
        checks,
        [
            "category",
            "control",
            "status",
            "details",
        ],
    )

    write_csv(
        archive / "screenshot_inventory.csv",
        image_details,
        [
            "filename",
            "width",
            "height",
            "aspect_ratio",
            "format",
            "mode",
            "size_bytes",
            "size_kb",
            "sha256",
        ],
    )

    write_csv(
        archive / "failed_controls.csv",
        failed_controls,
        [
            "category",
            "control",
            "status",
            "details",
        ],
    )

    summary = {
        "project": "CHENQO PharmaRisk Intelligence",
        "stage": "09E",
        "run_id": run_id,
        "required_screenshots": len(
            REQUIRED_SCREENSHOTS
        ),
        "readable_screenshots": len(image_details),
        "minimum_recommended_width": MIN_WIDTH,
        "minimum_recommended_height": MIN_HEIGHT,
        "controls_assessed": len(checks),
        "controls_passed": passed,
        "controls_failed": failed,
        "total_screenshot_bytes": sum(
            item["size_bytes"]
            for item in image_details
        ),
        "technical_validation_passed": failed == 0,
        "manual_visual_review_completed": False,
        "github_rendering_verified": False,
        "archive": str(archive),
    }

    with (
        archive / "visual_validation_summary.json"
    ).open("w", encoding="utf-8") as file:

        json.dump(summary, file, indent=4)

    print("\n" + "=" * 70)
    print("VISUAL ASSET VALIDATION COMPLETION")
    print("=" * 70)

    print(
        f"Required screenshots : "
        f"{len(REQUIRED_SCREENSHOTS)}"
    )

    print(
        f"Readable screenshots : "
        f"{len(image_details)}"
    )

    print(f"Controls assessed    : {len(checks)}")
    print(f"Controls passed      : {passed}")
    print(f"Controls failed      : {failed}")

    print(
        f"Technical status     : "
        f"{'PASS' if failed == 0 else 'FAIL'}"
    )

    print("Manual visual review : Pending")
    print("GitHub rendering     : Pending")
    print(f"Archive              : {archive}")

    print("=" * 70)

    return failed == 0


def main():

    print("=" * 70)
    print("CHENQO PHARMARISK INTELLIGENCE")
    print("STAGE 09E: VISUAL ASSET VALIDATION")
    print("=" * 70)

    validate_screenshots()
    validate_markdown_references()
    validate_screenshot_coverage()

    success = generate_reports()

    return 0 if success else 1


if __name__ == "__main__":

    raise SystemExit(main())

