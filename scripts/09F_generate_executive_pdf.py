
"""
CHENQO PharmaRisk Intelligence
Stage 09F.6: Executive PDF Report Generation

Author: Cheki Wangchuk
Version: 1.0.0

Converts the validated executive Markdown report
into a professionally formatted PDF document.

Data classification: Synthetic demonstration data.
"""

from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape

import hashlib
import json
import re
import shutil

import pandas as pd

from PIL import Image as PILImage
from pypdf import PdfReader

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    ParagraphStyle,
    getSampleStyleSheet,
)
from reportlab.lib.units import mm

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    LongTable,
    TableStyle,
    KeepTogether,
    ListFlowable,
    ListItem,
)

# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

REPORT_DIR = ROOT / "reports" / "executive"

EVIDENCE_DIR = REPORT_DIR / "evidence"

SOURCE = REPORT_DIR / "EXECUTIVE_REPORT.md"

OUTPUT = (
    REPORT_DIR / "CHENQO_Executive_Report.pdf"
)

RUN_ID = datetime.now().strftime(
    "%Y%m%d_%H%M%S_%f"
)

ARCHIVE = (
    ROOT
    / "reports"
    / "validation"
    / f"Stage09F6_{RUN_ID}"
)

ARCHIVE.mkdir(
    parents=True,
    exist_ok=True,
)

STAGED_PDF = ARCHIVE / OUTPUT.name

NAVY = colors.HexColor("#102B40")

TEAL = colors.HexColor("#168B91")

GRAY = colors.HexColor("#64748B")

LIGHT = colors.HexColor("#F1F5F9")

BORDER = colors.HexColor("#E2E8F0")

WHITE = colors.white

PAGE_WIDTH, PAGE_HEIGHT = A4

MARGIN = 19 * mm

CONTENT_WIDTH = PAGE_WIDTH - 2 * MARGIN

CHECKS = []

SOURCE_HASHES = {}

IMAGE_REFERENCES = []

SECTION_TITLES = []

# ============================================================
# 2. SUPPORTING FUNCTIONS
# ============================================================

def check(control, passed, details=""):

    status = "PASS" if bool(passed) else "FAIL"

    CHECKS.append({
        "control": control,
        "status": status,
        "details": str(details),
    })

    print(f"[{status}] {control}")

    if details:
        print(f"       {details}")

def sha256(path):

    digest = hashlib.sha256()

    with path.open("rb") as file:

        for block in iter(
            lambda: file.read(1024 * 1024),
            b"",
        ):
            digest.update(block)

    return digest.hexdigest()

def register_source(path):

    path = path.resolve()

    if not path.is_file():
        raise FileNotFoundError(path)

    if path not in SOURCE_HASHES:
        SOURCE_HASHES[path] = sha256(path)

    return path

def read_json(path):

    register_source(path)

    return json.loads(
        path.read_text(
            encoding="utf-8-sig"
        )
    )

def write_json(path, data):

    path.write_text(
        json.dumps(
            data,
            indent=4,
        ),
        encoding="utf-8",
    )

def normalize(text):

    replacements = {
        "\u2013": "-",
        "\u2014": "-",
        "\u2212": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u00a0": " ",
    }

    for original, replacement in (
        replacements.items()
    ):

        text = text.replace(
            original,
            replacement,
        )

    return text

def inline_markup(text):

    text = normalize(text)

    # Preserve link labels in the printable report.
    text = re.sub(
        r"\[([^\]]+)\]\([^)]+\)",
        r"\1",
        text,
    )

    text = escape(text)

    text = re.sub(
        r"\*\*(.+?)\*\*",
        r"<b>\1</b>",
        text,
    )

    text = re.sub(
        r"\*(.+?)\*",
        r"<i>\1</i>",
        text,
    )

    text = re.sub(
        r"`([^`]+)`",
        r"<font name='Courier'>\1</font>",
        text,
    )

    return text

# ============================================================
# 3. TYPOGRAPHY AND STYLES
# ============================================================

STYLES = getSampleStyleSheet()

STYLES.add(
    ParagraphStyle(
        name="CHBody",
        fontName="Helvetica",
        fontSize=10,
        leading=15,
        textColor=NAVY,
        spaceAfter=9,
        splitLongWords=True,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHSection",
        fontName="Helvetica-Bold",
        fontSize=19,
        leading=24,
        textColor=NAVY,
        spaceBefore=16,
        spaceAfter=12,
        keepWithNext=True,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHSubsection",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=17,
        textColor=TEAL,
        spaceBefore=12,
        spaceAfter=8,
        keepWithNext=True,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHCaption",
        fontName="Helvetica-Oblique",
        fontSize=8,
        leading=11,
        textColor=GRAY,
        alignment=TA_CENTER,
        spaceAfter=10,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHTableCell",
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=NAVY,
        splitLongWords=True,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHTableHeader",
        parent=STYLES["CHTableCell"],
        fontName="Helvetica-Bold",
        textColor=WHITE,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHDisclosure",
        parent=STYLES["CHBody"],
        fontSize=9,
        leading=13,
        backColor=LIGHT,
        borderPadding=10,
        spaceBefore=8,
        spaceAfter=12,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHCoverBrand",
        fontName="Helvetica-Bold",
        fontSize=32,
        leading=39,
        textColor=TEAL,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHCoverTitle",
        fontName="Helvetica-Bold",
        fontSize=29,
        leading=35,
        textColor=NAVY,
    )
)

STYLES.add(
    ParagraphStyle(
        name="CHCoverSubtitle",
        fontName="Helvetica",
        fontSize=15,
        leading=21,
        textColor=GRAY,
    )
)

# ============================================================
# 4. PAGE HEADER AND FOOTER
# ============================================================

def decorate_page(canvas, doc):

    canvas.saveState()

    canvas.setTitle(
        "Pharmaceutical Supply Chain Risk "
        "and Resilience Assessment"
    )

    canvas.setAuthor("Cheki Wangchuk")

    canvas.setSubject(
        "CHENQO PharmaRisk Intelligence "
        "Executive Business Intelligence Report"
    )

    if doc.page == 1:

        canvas.setFillColor(NAVY)

        canvas.rect(
            0,
            PAGE_HEIGHT - 12 * mm,
            PAGE_WIDTH,
            12 * mm,
            fill=1,
            stroke=0,
        )

        canvas.setFillColor(TEAL)

        canvas.rect(
            0,
            0,
            PAGE_WIDTH,
            8 * mm,
            fill=1,
            stroke=0,
        )

    else:

        canvas.setFont(
            "Helvetica-Bold",
            9,
        )

        canvas.setFillColor(NAVY)

        canvas.drawString(
            MARGIN,
            PAGE_HEIGHT - 12 * mm,
            "CHENQO | PharmaRisk Intelligence",
        )

        canvas.setStrokeColor(TEAL)

        canvas.setLineWidth(1.2)

        canvas.line(
            MARGIN,
            PAGE_HEIGHT - 15 * mm,
            PAGE_WIDTH - MARGIN,
            PAGE_HEIGHT - 15 * mm,
        )

        canvas.setStrokeColor(BORDER)

        canvas.line(
            MARGIN,
            15 * mm,
            PAGE_WIDTH - MARGIN,
            15 * mm,
        )

        canvas.setFillColor(GRAY)

        canvas.setFont("Helvetica", 8)

        canvas.drawString(
            MARGIN,
            10 * mm,
            "Synthetic demonstration data",
        )

        canvas.drawRightString(
            PAGE_WIDTH - MARGIN,
            10 * mm,
            f"Page {doc.page}",
        )

    canvas.restoreState()

# ============================================================
# 5. DOCUMENT BOOKMARKS
# ============================================================

class ExecutiveDocument(SimpleDocTemplate):

    def afterFlowable(self, flowable):

        if isinstance(flowable, Paragraph):

            if flowable.style.name == "CHSection":

                title = flowable.getPlainText()

                key = (
                    f"section_{len(SECTION_TITLES) + 1}"
                )

                self.canv.bookmarkPage(key)

                self.canv.addOutlineEntry(
                    title,
                    key,
                    level=0,
                    closed=False,
                )

                SECTION_TITLES.append(title)

# ============================================================
# 6. COVER PAGE
# ============================================================

def build_cover():

    story = [
        Spacer(1, 27 * mm),

        Paragraph(
            "CHENQO",
            STYLES["CHCoverBrand"],
        ),

        Paragraph(
            "PharmaRisk Intelligence",
            STYLES["CHCoverSubtitle"],
        ),

        Spacer(1, 22 * mm),

        Paragraph(
            "Pharmaceutical Supply Chain "
            "Risk and Resilience Assessment",
            STYLES["CHCoverTitle"],
        ),

        Spacer(1, 8 * mm),

        Paragraph(
            "Executive Business Intelligence Report",
            STYLES["CHCoverSubtitle"],
        ),

        Spacer(1, 16 * mm),

        Paragraph(
            "<b>Prepared by</b>",
            STYLES["CHBody"],
        ),

        Paragraph(
            "Cheki Wangchuk",
            STYLES["CHSubsection"],
        ),

        Paragraph(
            "Master of Science in Business Analytics",
            STYLES["CHBody"],
        ),

        Paragraph(
            "Bachelor of Science in Mathematics",
            STYLES["CHBody"],
        ),

        Spacer(1, 10 * mm),

        Paragraph(
            "Report version: 1.0.0",
            STYLES["CHBody"],
        ),

        Paragraph(
           datetime.now().strftime("%d %B %Y"),
            STYLES["CHBody"],
        ),

        Spacer(1, 7 * mm),

        Paragraph(
            "This report evaluates a fictional "
            "pharmaceutical supply chain using synthetic "
            "data. It is a research and professional "
            "portfolio demonstration.",
            STYLES["CHDisclosure"],
        ),

        Paragraph(
            "<b>Turning Data into Tomorrow</b>",
            STYLES["CHSubsection"],
        ),

        PageBreak(),
    ]

    return story

# ============================================================
# 7. MARKDOWN TABLE CONVERSION
# ============================================================

def split_table_row(line):

    line = line.strip().strip("|")

    return [
        cell.strip().replace(r"\|", "|")
        for cell in re.split(
            r"(?<!\\)\|",
            line,
        )
    ]

def build_table(lines):

    rows = [
        split_table_row(line)
        for line in lines
    ]

    if len(rows) < 2:
        raise ValueError("Invalid Markdown table")

    headers = rows[0]

    data = [
        [
            Paragraph(
                inline_markup(cell),
                STYLES["CHTableHeader"],
            )
            for cell in headers
        ]
    ]

    for row in rows[2:]:

        if len(row) != len(headers):

            raise ValueError(
                "Inconsistent table column count"
            )

        data.append([
            Paragraph(
                inline_markup(cell),
                STYLES["CHTableCell"],
            )
            for cell in row
        ])

    column_count = len(headers)

    # Allocate more width to descriptive columns.

    weights = []

    for index, header in enumerate(headers):

        longest = max(
            [len(header)]
            + [
                len(row[index])
                for row in rows[2:]
            ]
        )

        weights.append(
            max(
                8,
                min(longest, 42),
            )
        )

    widths = [
        CONTENT_WIDTH * weight / sum(weights)
        for weight in weights
    ]

    table = LongTable(
        data,
        colWidths=widths,
        repeatRows=1,
        hAlign="LEFT",
    )

    table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                NAVY,
            ),
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [WHITE, LIGHT],
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP",
            ),
            (
                "LEFTPADDING",
                (0, 0),
                (-1, -1),
                6,
            ),
            (
                "RIGHTPADDING",
                (0, 0),
                (-1, -1),
                6,
            ),
            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                7,
            ),
            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                7,
            ),
            (
                "LINEBELOW",
                (0, 0),
                (-1, 0),
                1,
                TEAL,
            ),
            (
                "LINEBELOW",
                (0, 1),
                (-1, -1),
                0.3,
                BORDER,
            ),
        ])
    )

    return table

# ============================================================
# 8. IMAGE CONVERSION
# ============================================================

def build_image(reference, caption):

    path = register_source(
        REPORT_DIR / reference
    )

    with PILImage.open(path) as image:

        original_width, original_height = (
            image.size
        )

        image.verify()

    maximum_height = 125 * mm

    scale = min(
        CONTENT_WIDTH / original_width,
        maximum_height / original_height,
    )

    width = original_width * scale

    height = original_height * scale

    figure = Image(
        str(path),
        width=width,
        height=height,
    )

    figure.hAlign = "CENTER"

    IMAGE_REFERENCES.append(reference)

    return KeepTogether([
        Spacer(1, 5 * mm),

        figure,

        Spacer(1, 2 * mm),

        Paragraph(
            inline_markup(caption),
            STYLES["CHCaption"],
        ),
    ])

# ============================================================
# 9. MARKDOWN PARSER
# ============================================================

def convert_markdown(content):

    lines = content.splitlines()

    start = next(
        index
        for index, line in enumerate(lines)
        if line.startswith(
            "## 1. Executive Summary"
        )
    )

    lines = lines[start:]

    story = build_cover()

    # Create a printable contents page.

    story.append(
        Paragraph(
            "Table of Contents",
            STYLES["CHSubsection"],
        )
    )

    for line in lines:

        if re.match(
            r"^## \d+\. ",
            line,
        ):

            story.append(
                Paragraph(
                    inline_markup(line[3:]),
                    STYLES["CHBody"],
                )
            )

    story.append(PageBreak())

    paragraph_buffer = []

    def flush_paragraph():

        if paragraph_buffer:

            text = " ".join(
                paragraph_buffer
            )

            story.append(
                Paragraph(
                    inline_markup(text),
                    STYLES["CHBody"],
                )
            )

            paragraph_buffer.clear()

    index = 0

    while index < len(lines):

        line = lines[index].strip()

        if not line:

            flush_paragraph()

            index += 1

            continue

        if line == "---":

            flush_paragraph()

            story.append(
                Spacer(1, 5 * mm)
            )

            index += 1

            continue

        if line.startswith("## "):

            flush_paragraph()

            story.append(
                Paragraph(
                    inline_markup(line[3:]),
                    STYLES["CHSection"],
                )
            )

            index += 1

            continue

        if line.startswith("### "):

            flush_paragraph()

            story.append(
                Paragraph(
                    inline_markup(line[4:]),
                    STYLES["CHSubsection"],
                )
            )

            index += 1

            continue

        if line.startswith("|"):

            flush_paragraph()

            table_lines = []

            while (
                index < len(lines)
                and lines[index]
                .strip()
                .startswith("|")
            ):

                table_lines.append(
                    lines[index].strip()
                )

                index += 1

            story.append(
                build_table(table_lines)
            )

            story.append(
                Spacer(1, 5 * mm)
            )

            continue

        image_match = re.fullmatch(
            r"!\[([^\]]*)\]\(([^)]+)\)",
            line,
        )

        if image_match:

            flush_paragraph()

            caption, reference = (
                image_match.groups()
            )

            story.append(
                build_image(
                    reference,
                    caption,
                )
            )

            index += 1

            # Avoid duplicating Markdown captions.

            next_index = index

            while (
                next_index < len(lines)
                and not lines[next_index].strip()
            ):
                next_index += 1

            if (
                next_index < len(lines)
                and lines[next_index]
                .strip()
                .startswith("*Figure ")
            ):

                index = next_index + 1

            continue

        if line.startswith(">"):

            flush_paragraph()

            quote_lines = []

            while (
                index < len(lines)
                and lines[index]
                .strip()
                .startswith(">")
            ):

                quote_lines.append(
                    lines[index]
                    .strip()[1:]
                    .strip()
                )

                index += 1

            story.append(
                Paragraph(
                    inline_markup(
                        " ".join(quote_lines)
                    ),
                    STYLES["CHDisclosure"],
                )
            )

            continue

        list_match = re.match(
            r"^(-|\d+\.)\s+(.+)",
            line,
        )

        if list_match:

            flush_paragraph()

            marker, text = list_match.groups()

            item_lines = [text]

            index += 1

            while (
                index < len(lines)
                and lines[index].startswith("  ")
                and lines[index].strip()
                and not re.match(
                    r"^\s*(-|\d+\.)\s+",
                    lines[index],
                )
            ):

                item_lines.append(
                    lines[index].strip()
                )

                index += 1

            bullet = (
                "•"
                if marker == "-"
                else marker
            )

            story.append(
                Paragraph(
                    inline_markup(
                        " ".join(item_lines)
                    ),
                    STYLES["CHBody"],
                    bulletText=bullet,
                )
            )

            continue

        paragraph_buffer.append(line)

        index += 1

    flush_paragraph()

    return story

# ============================================================
# 10. SOURCE READINESS
# ============================================================

def validate_readiness():

    summary = read_json(
        EVIDENCE_DIR
        / "markdown_report_summary.json"
    )

    check(
        "Markdown technical validation",
        summary.get(
            "technical_validation_passed"
        ) is True,
    )

    check(
        "Markdown report published",
        summary.get("report_published") is True,
    )

    register_source(SOURCE)

    content = SOURCE.read_text(
        encoding="utf-8-sig"
    )

    actual_words = len(content.split())
    expected_words = summary["report_words"]
    check(
        "Markdown report word count",
        actual_words == expected_words,
        f"Expected: {expected_words:,}; Actual: {actual_words:,}",
    )

    normalized_bytes = len(content.encode("utf-8"))
    expected_bytes = summary["report_bytes"]
    physical_bytes = SOURCE.stat().st_size
    check(
        "Markdown normalized UTF-8 byte count",
        normalized_bytes == expected_bytes,
        (
            f"Expected: {expected_bytes:,}; "
            f"Normalized: {normalized_bytes:,}; "
            f"Physical: {physical_bytes:,}"
        ),
    )

    check(
        "Required analytical sections",
        len(
            re.findall(
                r"^## \d+\. ",
                content,
                flags=re.MULTILINE,
            )
        ) == 16,
    )

    inventory_path = register_source(
        EVIDENCE_DIR / "chart_inventory.csv"
    )

    inventory = pd.read_csv(
        inventory_path
    )

    check(
        "Chart inventory coverage",
        len(inventory) == 18,
    )

    for _, row in inventory.iterrows():

        path = register_source(
            REPORT_DIR
            / "charts"
            / row["filename"]
        )

        check(
            f"Chart fingerprint: {path.name}",
            SOURCE_HASHES[path]
            == row["sha256"],
        )

    if any(
        item["status"] == "FAIL"
        for item in CHECKS
    ):

        raise RuntimeError(
            "PDF source readiness failed."
        )

    return content

# ============================================================
# 11. PDF GENERATION
# ============================================================

def generate_pdf(content):

    story = convert_markdown(content)

    document = ExecutiveDocument(
        str(STAGED_PDF),
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=23 * mm,
        bottomMargin=22 * mm,
        title=(
            "Pharmaceutical Supply Chain "
            "Risk and Resilience Assessment"
        ),
        author="Cheki Wangchuk",
    )

    document.build(
        story,
        onFirstPage=decorate_page,
        onLaterPages=decorate_page,
    )

# ============================================================
# 12. PDF TECHNICAL VALIDATION
# ============================================================

def validate_pdf():

    check(
        "PDF file generated",
        STAGED_PDF.is_file(),
    )

    reader = PdfReader(
        str(STAGED_PDF)
    )

    page_count = len(reader.pages)

    check(
        "PDF contains multiple pages",
        page_count > 1,
        f"{page_count} pages",
    )

    extracted_text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    check(
        "PDF text is extractable",
        len(extracted_text.split()) >= 1500,
    )

    check(
        "Author metadata",
        reader.metadata.author
        == "Cheki Wangchuk",
    )

    check(
        "PDF is not encrypted",
        not reader.is_encrypted,
    )

    check(
        "All principal sections converted",
        sum(
            bool(
                re.match(
                    r"^\d+\. ",
                    title,
                )
            )
            for title in SECTION_TITLES
        ) == 16,
    )

    check(
        "Executive charts converted",
        sum(
            reference.startswith("charts/")
            for reference in IMAGE_REFERENCES
        ) == 18,
    )

    check(
        "Dashboard screenshots converted",
        sum(
            "assets/screenshots/" in reference
            for reference in IMAGE_REFERENCES
        ) == 8,
    )

    check(
        "PDF bookmarks available",
        len(reader.outline) >= 16,
    )

    check(
        "Synthetic data disclosure",
        "synthetic" in extracted_text.lower(),
    )

    check(
        "Executive conclusion present",
        "Executive Conclusion"
        in extracted_text,
    )

    for path, fingerprint in SOURCE_HASHES.items():

        check(
            f"Source unchanged: {path.name}",
            path.is_file()
            and sha256(path) == fingerprint,
        )

    return page_count

# ============================================================
# 13. CONTROLLED PUBLICATION
# ============================================================

def publish(page_count):

    validation = pd.DataFrame(CHECKS)

    validation.to_csv(
        ARCHIVE / "pdf_validation.csv",
        index=False,
    )

    failures = validation[
        validation["status"] == "FAIL"
    ]

    failures.to_csv(
        ARCHIVE / "failed_controls.csv",
        index=False,
    )

    success = (
        failures.empty
        and STAGED_PDF.is_file()
        and page_count > 1
    )

    if success:

        shutil.copy2(
            STAGED_PDF,
            OUTPUT,
        )

    summary = {
        "project":
            "CHENQO PharmaRisk Intelligence",
        "stage": "09F.6",
        "run_id": RUN_ID,
        "pdf_published": success,
        "pdf_pages": page_count,
        "pdf_bytes":
            STAGED_PDF.stat().st_size
            if STAGED_PDF.is_file()
            else 0,
        "principal_sections": sum(
            bool(re.match(r"^\d+\. ", title))
            for title in SECTION_TITLES
        ),
        "executive_charts": sum(
            ref.startswith("charts/")
            for ref in IMAGE_REFERENCES
        ),
        "dashboard_screenshots": sum(
            "assets/screenshots/" in ref
            for ref in IMAGE_REFERENCES
        ),
        "controls_assessed": len(validation),
        "controls_passed": int(
            validation["status"]
            .eq("PASS")
            .sum()
        ),
        "controls_failed": len(failures),
        "technical_validation_passed": success,
        "manual_visual_review_completed": False,
        "independent_pdf_rendering_verified": False,
        "data_classification":
            "Synthetic demonstration data",
        "pdf_sha256":
            sha256(STAGED_PDF)
            if STAGED_PDF.is_file()
            else None,
        "archive": str(ARCHIVE),
    }

    summary_path = (
        ARCHIVE / "pdf_report_summary.json"
    )

    write_json(
        summary_path,
        summary,
    )

    if success:

        shutil.copy2(
            summary_path,
            EVIDENCE_DIR
            / "pdf_report_summary.json",
        )

        shutil.copy2(
            ARCHIVE / "pdf_validation.csv",
            EVIDENCE_DIR
            / "pdf_report_validation.csv",
        )

    print("\n" + "=" * 70)

    print("EXECUTIVE PDF REPORT COMPLETION")

    print("=" * 70)

    for key, value in summary.items():

        print(f"{key:38}: {value}")

    return 0 if success else 1

# ============================================================
# 14. MAIN EXECUTION
# ============================================================

def main():

    print("=" * 70)

    print("CHENQO PHARMARISK INTELLIGENCE")

    print("STAGE 09F.6: EXECUTIVE PDF REPORT")

    print("=" * 70)

    page_count = 0

    try:

        content = validate_readiness()

        generate_pdf(content)

        page_count = validate_pdf()

    except Exception as error:

        check(
            "PDF generation execution",
            False,
            f"{type(error).__name__}: {error}",
        )

    return publish(page_count)

if __name__ == "__main__":

    raise SystemExit(main())