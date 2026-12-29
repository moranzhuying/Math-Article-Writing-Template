"""Compile citation examples and verify the entries in their PDF tables
of contents.
"""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ARTICLE = Path(__file__).resolve().parents[1]
TITLE = "参考文献"


def run(command, log_path):
    with log_path.open("wb") as log:
        completed = subprocess.run(
            command, cwd=ARTICLE, stdout=log, stderr=subprocess.STDOUT
        )
    if completed.returncode:
        raise RuntimeError(f"Command failed ({completed.returncode}). See {log_path}")


def compile_entry(entry, output, xelatex, biber=None):
    output.mkdir()
    name = Path(entry).stem
    engine = [
        xelatex,
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-output-directory={output}",
        entry,
    ]
    run(engine, output / "xelatex-1.txt")
    if biber:
        run(
            [
                biber,
                f"--input-directory={output}",
                f"--output-directory={output}",
                name,
            ],
            output / "biber.txt",
        )
    for number in range(2, 4 if biber else 3):
        run(engine, output / f"xelatex-{number}.txt")

    log_path = output / f"{name}.log"
    log = log_path.read_text(encoding="utf-8", errors="replace")
    if re.search(
        r"^!|undefined|multiply defined|Missing character:|Overfull|Please \(re\)run Biber",
        log,
        re.IGNORECASE | re.MULTILINE,
    ):
        raise RuntimeError(f"XeLaTeX errors or unresolved warnings. See {log_path}")
    pdf_path = output / f"{name}.pdf"
    if not pdf_path.is_file():
        raise RuntimeError(f"XeLaTeX did not produce {pdf_path}")
    return pdf_path


def verify_bibliography(fitz, pdf_path, heading, expected_citation):
    toc = pdf_path.with_suffix(".toc").read_text(encoding="utf-8")
    entries = re.findall(
        r"\\contentsline\s*\{section\}\{"
        + re.escape(heading)
        + r"\}\{(\d+)\}\{([^{}]+)\}",
        toc,
    )
    if len(entries) != 1:
        raise AssertionError(
            f"Expected one entry for {heading!r} in {pdf_path.with_suffix('.toc')}"
        )
    number, anchor = entries[0]
    index = int(number) - 1
    with fitz.open(pdf_path) as pdf:
        if not 0 <= index < len(pdf):
            raise AssertionError(f"Invalid bibliography page {number} in {pdf_path}")
        target = pdf[index]
        heading_rects = target.search_for(heading)
        if len(heading_rects) != 1:
            raise AssertionError(
                f"Expected the printed heading on page {number} of {pdf_path}"
            )
        if expected_citation not in " ".join(target.get_text().split()):
            raise AssertionError(
                f"Expected bibliography entry on page {number} of {pdf_path}"
            )
        links = []
        for page in pdf:
            if page.number == index:
                continue
            labels = page.search_for(heading)
            for link in page.get_links():
                if not any(rect.intersects(link["from"]) for rect in labels):
                    continue
                ref = link["xref"]
                keys = [pdf.xref_get_key(ref, key)[1] for key in ("A/D", "Dest")]
                if anchor in keys:
                    links.append(link)
        if len(links) != 1 or links[0].get("page") != index:
            raise AssertionError(
                f"PDF link for {anchor!r} does not jump to page {number}: {links}"
            )
        # Name-tree destinations use PDF's bottom-left coordinate
        # system.
        named = pdf.resolve_names().get(anchor)
        if not named or named["page"] != index:
            raise AssertionError(
                f"PDF name tree does not resolve {anchor!r} to page {number}"
            )
        point = fitz.Point(named["to"]) * target.transformation_matrix
        heading_y = heading_rects[0].y0
        if not heading_y - 40 <= point.y <= heading_y + 2:
            raise AssertionError(
                f"PDF link for {anchor!r} misses the heading: "
                f"destination y={point.y:.1f}, heading y={heading_y:.1f}"
            )
        if heading == TITLE and not any(
            "[1]" in page.get_text() for page in pdf if page.number < index
        ):
            raise AssertionError(
                f"Missing printed citation before the bibliography in {pdf_path}"
            )
    print(
        f"PASS: {pdf_path.name}, one TOC link to {heading!r} on page {number}",
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "build_root", type=Path, help="Directory for isolated build artifacts"
    )
    parser.add_argument("--xelatex", default=shutil.which("xelatex"))
    parser.add_argument("--biber", default=shutil.which("biber"))
    args = parser.parse_args()
    if not args.xelatex or not args.biber:
        parser.error("Install XeLaTeX and Biber or provide their executable paths.")
    try:
        import pymupdf as fitz
    except ImportError:
        parser.error(
            "The PDF anchor check requires PyMuPDF (python -m pip install pymupdf)."
        )

    build_root = args.build_root.resolve()
    build_root.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix="article-bibliography-", dir=build_root))
    print(stage, flush=True)
    none = compile_entry(
        "examples/equation-reference.tex", stage / "none", args.xelatex
    )
    with fitz.open(none) as pdf:
        if TITLE in none.with_suffix(".toc").read_text(encoding="utf-8") or any(
            TITLE in page.get_text() for page in pdf
        ):
            raise AssertionError(f"Unexpected bibliography in {none}")
    aux = none.with_suffix(".aux").read_text(encoding="utf-8")
    if r"\newlabel{eq:square-sum}" not in aux:
        raise AssertionError("Equation example did not produce a cross-reference label")
    print(
        "PASS: equation-reference.tex, equation label and no bibliography", flush=True
    )

    for entry, mode, engine, heading, citation in (
        ("examples/manual-citation.tex", "manual", None, TITLE, "Knuth"),
        ("examples/biber-citation.tex", "biber", args.biber, TITLE, "Knuth"),
        ("demo.tex", "demo", None, "Appendix B 参考文献", "Bourbaki"),
    ):
        pdf = compile_entry(entry, stage / mode, args.xelatex, engine)
        verify_bibliography(fitz, pdf, heading, citation)


if __name__ == "__main__":
    main()
