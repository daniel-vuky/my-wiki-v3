#!/usr/bin/env python3
"""Draws the graphics of the README. Run it after a change: python3 assets/generate.py"""

from html import escape
from pathlib import Path
from typing import List, Tuple

HERE = Path(__file__).resolve().parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
SERIF = "Newsreader,'Iowan Old Style',Charter,Georgia,'Times New Roman',serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
# The four accents of the app, in a shade that reads on a light and on a dark page.
AMBER, TEAL, BLUE, ROSE = "#c98a2b", "#2f9483", "#4484c4", "#c9636f"

# Every panel brings its own background: the light and the dark theme of the app.
STYLE = """
.bg{fill:#ffffff}.edge{stroke:#e7e3db}.ink{fill:#1d1c19}.soft{fill:#6a6862}.rail{stroke:#e7e3db}.rule{stroke:#1d1c19;opacity:.06}
@media (prefers-color-scheme: dark){.bg{fill:#111317}.edge{stroke:#343943}.ink{fill:#e9eaee}.soft{fill:#a3a7b2}.rail{stroke:#343943}.rule{stroke:#e9eaee;opacity:.06}}
.run{stroke-dasharray:6 14;animation:run 1.4s linear infinite}
@keyframes run{to{stroke-dashoffset:-20}}
@media (prefers-reduced-motion: reduce){*{animation:none!important}}
"""


def svg(name: str, width: int, height: int, title: str, body: str) -> None:
    text = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">\n'
        f"<title>{escape(title)}</title>\n<style>{STYLE}</style>\n{body}\n</svg>\n"
    )
    (HERE / name).write_text(text, encoding="utf-8")


def text(x: float, y: float, words: str, size: int, css: str = "ink", weight: int = 400, anchor: str = "middle", font: str = SANS, extra: str = "") -> str:
    return (
        f'<text x="{x}" y="{y}" class="{css}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}" {extra}>{escape(words)}</text>'
    )


def panel(width: int, height: int) -> str:
    return f'<rect class="bg edge" x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" stroke-width="1.5"/>'


def gradient(name: str, start: int, end: int) -> str:
    # In the units of the page: a level line has no height, so a gradient relative to it is not drawn.
    return (
        f'<linearGradient id="{name}" gradientUnits="userSpaceOnUse" x1="{start}" x2="{end}" y1="0" y2="0"><stop offset="0" stop-color="{AMBER}"/>'
        f'<stop offset=".5" stop-color="{ROSE}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>'
    )


def header() -> None:
    # Ruled paper instead of a grid: this is a place to write.
    rules = "".join(f'<path class="rule" d="M1 {y}H1199"/>' for y in range(36, 280, 28))
    rules += f'<path d="M92 1V279" stroke="{ROSE}" stroke-width="1.5" opacity=".35"/>'
    words = [("WRITE", AMBER), ("ORGANISE", ROSE), ("FIND", BLUE), ("KEEP", TEAL)]
    places = [270, 490, 710, 930]
    row = f'<path class="rail" d="M{places[0]} 218H{places[-1]}" stroke-width="2"/>'
    row += f'<path class="run" d="M{places[0]} 218H{places[-1]}" stroke="url(#line)" stroke-width="2"/>'
    for (label, colour), x in zip(words, places):
        row += f'<circle class="bg" cx="{x}" cy="218" r="8" stroke="{colour}" stroke-width="3"/>'
        row += text(x, 248, label, 13, "soft", 600, font=MONO, extra='letter-spacing="1"')
    title = (
        f'<text x="600" y="122" font-family="{SERIF}" font-size="100" font-weight="600" letter-spacing="-2" '
        'text-anchor="middle" fill="url(#word)">Folio</text>'
    )
    svg("header.svg", 1200, 280, "Folio: a writing-first wiki you host yourself",
        f"<defs>{gradient('word', 490, 710)}{gradient('line', places[0], places[-1])}</defs>{panel(1200, 280)}{rules}{title}"
        + text(600, 170, "A writing-first wiki you host yourself.", 26, "soft", font=SERIF, extra='font-style="italic"') + row)


def divider() -> None:
    svg("divider.svg", 1200, 12, "",
        f"<defs>{gradient('g', 480, 720)}</defs>"
        '<path class="rail" d="M0 6H1200" stroke-width="1.5"/>'
        '<path d="M480 6H720" stroke="url(#g)" stroke-width="3" stroke-linecap="round"/>')


def flow(name: str, title: str, colour: str, steps: List[Tuple[str, str]]) -> None:
    """Numbered steps on a line."""
    height, top = 170, 58
    gap = 960 / (len(steps) - 1)
    xs = [120 + i * gap for i in range(len(steps))]
    body = panel(1200, height)
    body += f'<path class="rail" d="M{xs[0]} {top}H{xs[-1]}" stroke-width="3"/>'
    body += f'<path class="run" d="M{xs[0]} {top}H{xs[-1]}" stroke="{colour}" stroke-width="3"/>'
    for i, ((label, note), x) in enumerate(zip(steps, xs), 1):
        body += f'<circle class="bg" cx="{x}" cy="{top}" r="25" stroke="{colour}" stroke-width="3"/>'
        body += f'<text x="{x}" y="{top + 6}" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="700" fill="{colour}">{i:02}</text>'
        body += text(x, top + 56, label, 18, "ink", 650) + text(x, top + 80, note, 14, "soft")
    svg(name, 1200, height, title, body)


def stack() -> None:
    """The four containers, and the one port that is open."""
    def box(x: int, y: int, label: str, note: str, colour: str) -> str:
        return (
            f'<rect class="bg" x="{x}" y="{y}" width="190" height="78" rx="12" stroke="{colour}" stroke-width="2.5"/>'
            + text(x + 95, y + 35, label, 19, "ink", 700, font=MONO) + text(x + 95, y + 58, note, 14, "soft")
        )

    def link(path: str, colour: str) -> str:
        return (f'<path class="rail" d="{path}" fill="none" stroke-width="3"/>'
                f'<path class="run" d="{path}" fill="none" stroke="{colour}" stroke-width="3"/>')

    body = panel(1200, 300)
    body += '<rect class="edge" x="370" y="28" width="800" height="244" rx="14" fill="none" stroke-width="2" stroke-dasharray="5 6"/>'
    body += text(394, 56, "PRIVATE DOCKER NETWORK", 13, "soft", 600, "start", MONO, 'letter-spacing="1"')
    body += link("M230 150H400", AMBER) + link("M590 150H680", ROSE)
    body += link("M870 150H910V106H950", BLUE) + link("M870 150H910V206H950", TEAL)
    body += text(300, 136, "WEB_PORT", 13, "soft", 600, font=MONO)
    body += box(40, 111, "browser", "or your proxy", AMBER)
    body += box(400, 111, "web", "nginx, the only port", AMBER)
    body += box(680, 111, "api", "Fastify", ROSE)
    body += box(950, 67, "db", "PostgreSQL", BLUE)
    body += box(950, 167, "redis", "sessions, cache", TEAL)
    svg("stack.svg", 1200, 300, "The browser or your proxy reaches web on WEB_PORT. web reaches api, and api reaches db and redis, on a private Docker network.", body)


def card(name: str, colour: str, title: str, lines: List[str], tag: str) -> None:
    body = panel(380, 190) + f'<path d="M17 2H363" stroke="{colour}" stroke-width="4" stroke-linecap="round"/>'
    body += text(28, 58, title, 28, "ink", 600, "start", SERIF)
    for i, line in enumerate(lines):
        body += text(28, 90 + i * 24, line, 16, "soft", anchor="start")
    width = 20 + len(tag) * 8.2
    body += f'<rect x="28" y="142" width="{width}" height="26" rx="13" fill="{colour}" opacity=".14"/>'
    body += f'<text x="{28 + width / 2}" y="160" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="600" fill="{colour}">{escape(tag)}</text>'
    svg(name, 380, 190, f"{title}: {' '.join(lines)}", body)


def main() -> None:
    header()
    divider()
    stack()
    card("card-write.svg", AMBER, "Write", ["Type / for a block. It saves", "while you write."], "block editor")
    card("card-organise.svg", ROSE, "Organise", ["Folders inside folders, tags", "and favourites."], "folders + tags")
    card("card-find.svg", BLUE, "Find", ["Type the start of a word and", "see it highlighted."], "full-text search")
    flow("flow-start.svg", "Clone, Google client, settings, start, sign in", AMBER, [
        ("Clone", "this repository"), ("Google client", "for the sign-in"), ("Settings", "in .env"),
        ("Start", "docker compose up"), ("Write", "sign in and begin")])


if __name__ == "__main__":
    main()
