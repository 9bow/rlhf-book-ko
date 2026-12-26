#!/usr/bin/env python3
"""Build a Colloquium slide deck for rlhfbook.com (HTML, assets, PDF, share image).

Sets site-wide defaults when omitted from deck frontmatter:
  - canonical `url` (e.g. https://rlhfbook.com/teach/rl-systems-2026/)
  - `share_image: share.png` (Open Graph / Twitter large-image card captured from slide 1)
  - `pdf: slides.pdf` (shows the native PDF button alongside Copy slide)

Assets are copied into `out_dir/assets/` before headless Chromium renders
`slides.pdf` and `share.png`, so every relative asset resolves cleanly and no
build artifacts are written next to the markdown source. Plausible analytics is
injected into `index.html` after export so headless Chromium builds stay offline
from analytics while every published deck is tracked on rlhfbook.com.
"""

from __future__ import annotations

import argparse
import base64
import mimetypes
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_assets

from colloquium.build import _write_text_atomic, build_deck
from colloquium.export import export_pdf, export_share_image
from colloquium.parse import parse_file, parse_frontmatter

_OG_IMAGE_RE = re.compile(r'(<meta property="og:image" content="[^"]+">)')

# Same Plausible snippet used across book/templates/*.html and book/rl-cheatsheet/index.html.
_PLAUSIBLE_SNIPPET = """<!-- Privacy-friendly analytics by Plausible -->
<script async src="https://plausible.io/js/pa-Rr3_iGtVZcPHhxkdbyDIb.js"></script>
<script>
  window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};
  plausible.init()
</script>
"""


def _inject_og_dimensions(html: str, width: int, height: int) -> str:
    if 'property="og:image:width"' in html:
        return html
    replacement = (
        r"\1\n"
        f'<meta property="og:image:width" content="{width}">\n'
        f'<meta property="og:image:height" content="{height}">'
    )
    return _OG_IMAGE_RE.sub(replacement, html, count=1)


def _inject_plausible(html: str) -> str:
    if "plausible.io/js/pa-" in html:
        return html
    if "</head>" not in html:
        raise ValueError("Built deck HTML is missing </head>")
    return html.replace("</head>", f"{_PLAUSIBLE_SNIPPET}</head>", 1)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Path to the deck markdown file")
    parser.add_argument("out_dir", help="Output directory (e.g. build/html/teach/rl-systems-2026)")
    parser.add_argument("--url", required=True, help="Canonical public URL for the deck directory")
    parser.add_argument(
        "--share-scale",
        type=float,
        default=2.0,
        help="Device scale factor for the 1280x720 cover-slide share image (default: 2.0 -> 2560x1440)",
    )
    args = parser.parse_args(argv)

    src = Path(args.source).resolve()
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    deck = parse_file(str(src))

    if not (deck.url or "").strip():
        deck.url = args.url.rstrip("/") + "/"

    generate_share_png = False
    if deck.share_image is False or not deck.share_image:
        deck.share_image = "share.png"
        generate_share_png = True
    elif deck.share_image is True or (
        isinstance(deck.share_image, str) and deck.share_image.strip().lower() in {"auto", "true", "share.png"}
    ):
        deck.share_image = "share.png"
        generate_share_png = True

    if deck.pdf is False or not deck.pdf:
        deck.pdf = "slides.pdf"

    html = build_deck(deck, output_stem="index")
    # Colloquium generates English reference labels even for translated decks.
    metadata, _ = parse_frontmatter(src.read_text(encoding="utf-8"))
    if metadata.get("lang") == "ko":
        html = html.replace('<html lang="en">', '<html lang="ko">', 1)
        if src.parent.name in {"course", "extras", "SALA-2026"}:
            html = html.replace('<html lang="ko">', '<html lang="ko" class="course-deck">', 1)
        for role, label in (("User", "사용자"), ("Assistant", "어시스턴트"), ("System", "시스템")):
            html = html.replace(f'class="colloquium-message-role-name">{role}<', f'class="colloquium-message-role-name">{label}<')
        css = Path(__file__).with_name("korean.css").read_text(encoding="utf-8")
        html = html.replace("</head>", f"<style>\n{css}</style>\n</head>", 1)
        html = html.replace("<h2>References</h2>", "<h2>참고문헌</h2>")
        html = html.replace("<h2>References (", "<h2>참고문헌 (")
        html = html.replace('class="colloquium-ref-url">[link]', 'class="colloquium-ref-url">[원문]')
    if generate_share_png:
        width = round(1280 * args.share_scale)
        height = round(720 * args.share_scale)
        html = _inject_og_dimensions(html, width, height)

    html_path = out_dir / "index.html"
    _write_text_atomic(str(html_path), html)
    if not html_path.is_file() or html_path.stat().st_size == 0:
        print(f"ERROR: failed to write {html_path}", file=sys.stderr)
        return 1

    # Copy referenced assets before Chromium exports PDF and share.png.
    deck_assets.copy_assets(src, out_dir)

    pdf_path = out_dir / "slides.pdf"
    # Chromium can print before the local server finishes serving later figures.
    # Embed images only in the temporary print copy, keeping the web deck small.
    print_html = html
    for rel in deck_assets.referenced_assets(src):
        mime, _ = mimetypes.guess_type(rel)
        if mime and mime.startswith("image/") and f'src="{rel}"' in print_html:
            data = base64.b64encode((out_dir / rel).read_bytes()).decode("ascii")
            print_html = print_html.replace(f'src="{rel}"', f'src="data:{mime};base64,{data}"')
    print_path = out_dir / ".print.html"
    _write_text_atomic(str(print_path), print_html)
    try:
        pdf_result = export_pdf(str(print_path), str(pdf_path))
    finally:
        print_path.unlink(missing_ok=True)
    if not pdf_result or not pdf_path.is_file() or pdf_path.stat().st_size == 0:
        print(f"ERROR: failed to export PDF {pdf_path}", file=sys.stderr)
        return 1

    if generate_share_png:
        share_path = out_dir / "share.png"
        share_result = export_share_image(str(html_path), str(share_path), scale=args.share_scale)
        if not share_result or not share_path.is_file() or share_path.stat().st_size == 0:
            print(f"ERROR: failed to export share image {share_path}", file=sys.stderr)
            return 1

    # Inject Plausible after Chromium exports so builds do not hit plausible.io.
    _write_text_atomic(str(html_path), _inject_plausible(html))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
