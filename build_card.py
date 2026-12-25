"""Build dark_mode.svg and light_mode.svg for the profile README.

Edit ROWS below, then run: python3 build_card.py
"""
from html import escape
from pathlib import Path

COLS = 58  # width of the info column, in characters


def heading(title):
    return [("text b", title), ("dots", " " + "─" * (COLS - len(title) - 1))]


def field(key, value):
    dots = COLS - len(key) - len(value) - 3
    if dots < 2:
        raise ValueError(f"Too long for the card: {key}: {value}")
    return [("key", key), ("text", ":"), ("dots", f" {'.' * dots} "), ("value", value)]


def animated(key, values):
    """The same field with several values, shown one after another."""
    return [field(key, value) for value in values]


def progress(percent):
    filled = percent // 10
    label = f"{percent}%".rjust(4, "\u00a0")  # SVG squeezes ordinary repeated spaces
    return f"{'█' * filled}{'░' * (10 - filled)} {label}"


ROWS = [
    heading("zakariae@benzouitine"),
    field("Role", "AI/Data Engineer"),
    field("OS", "Omarchy Linux"),
    field("IDE", "T3 Code"),
    field("Agent", "Claude Code"),
    field("Uptime", "powered by atay"),
    field("Repos", "157 total, 154 private"),
    [("text", "visibility = "), ("value", '"public"'), ("key", " if "), ("text", "for_fun"), ("key", " else "), ("value", '"private"')],
    [],
    heading("AI Engineering"),
    field("AI.Agents", "Multi-Agent Systems, LangGraph"),
    field("AI.Retrieval", "RAG, Vector Search"),
    field("AI.Tools", "MCP, Tool Calling"),
    field("AI.Quality", "LLM Evaluation"),
    [],
    heading("Data & Cloud"),
    field("Languages", "Python, SQL, TypeScript"),
    animated("Rewrite.In.Rust", [progress(0), progress(30), progress(60), progress(90), progress(99), "borrow checker said no"]),
    field("Data", "Pipelines/ETL, Postgres, BigQuery"),
    field("Backend", "FastAPI, Celery, Redis"),
    field("Cloud", "GCP, Docker, Terraform, CI/CD"),
    [],
    heading("Contact"),
    field("Portfolio", "benzouitine.vercel.app"),
    field("LinkedIn", "in/zakariaebenzouitine"),
    field("Medium", "@AI_with_Zakariae"),
    [],
    [("key", "$ "), ("comment", "sudo make it-happen "), ("text", "█")],
]

HERE = Path(__file__).parent
WIDTH, HEIGHT = 960, 555
FRAME = 1.4  # seconds per step of an animated row
THEMES = {
    "dark": dict(bg="#161b22", text="#f0f6fc", key="#ffa657", value="#a5d6ff", dots="#616e7f", comment="#7ee787"),
    "light": dict(bg="#f6f8fa", text="#1f2328", key="#953800", value="#0a3069", dots="#8c959f", comment="#116329"),
}


def text_row(y, spans, attributes=""):
    """One line, pinned to an exact width so any fallback monospace font lines up."""
    length = sum(len(content) for _, content in spans) * 8.7
    body = "".join(f'<tspan class="{css}">{escape(content)}</tspan>' for css, content in spans)
    return f'<text{attributes} x="428" y="{y}" textLength="{length:.1f}" lengthAdjust="spacingAndGlyphs">{body}</text>'


def row(y, spans):
    if not isinstance(spans[0], list):
        return text_row(y, spans)
    # Without animation support, or with reduced motion, only the first value shows.
    frames = "\n".join(text_row(y, frame, f' class="f" style="animation-delay:{i * FRAME:.1f}s"') for i, frame in enumerate(spans))
    return f"<g>{frames}</g>"


def animation():
    """Each frame shows for one step; the last one stays for three so the joke can be read."""
    count = max(len(spans) for spans in ROWS if spans and isinstance(spans[0], list))
    steps = count + 2
    share = 100 / steps
    hide = f"@keyframes f{{0%{{opacity:1}}{share:.3f}%{{opacity:0}}100%{{opacity:0}}}}"
    stay = f"@keyframes l{{0%{{opacity:1}}{share * 3:.3f}%{{opacity:0}}100%{{opacity:0}}}}"
    run = f"{steps * FRAME:.1f}s step-end infinite"
    return (
        ".f{opacity:0}.f:first-of-type{opacity:1}"
        f"{hide}{stay}@media (prefers-reduced-motion:no-preference){{.f{{opacity:0;animation:f {run}}}.f:last-of-type{{animation-name:l}}}}"
    )


def render(theme):
    colors = THEMES[theme]
    css = "".join(f".{name}{{fill:{colors[name]}}}" for name in ("text", "key", "value", "dots", "comment"))
    rows = "\n".join(row(round(35 + i * 18.5, 1), spans) for i, spans in enumerate(ROWS) if spans)
    portrait = (HERE / f"portrait_{theme}.svgfrag").read_text()
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
        f'role="img" aria-label="Zakariae Benzouitine, AI/Data Engineer">\n'
        f"<style>text{{font-family:ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace}}"
        f".b{{font-weight:700}}{css}{animation()}</style>\n"
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="14" fill="{colors["bg"]}"/>\n'
        f'<g transform="translate(30 44)">{portrait}</g>\n<g font-size="14.5">\n{rows}\n</g>\n</svg>\n'
    )


if __name__ == "__main__":
    for theme in THEMES:
        (HERE / f"{theme}_mode.svg").write_text(render(theme))
