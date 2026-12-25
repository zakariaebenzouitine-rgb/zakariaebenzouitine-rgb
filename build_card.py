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


ROWS = [
    heading("zakariae@benzouitine"),
    field("Role", "AI/Data Engineer"),
    field("OS", "Omarchy Linux"),
    field("IDE", "T3 Code"),
    field("Agent", "Claude Code"),
    field("Uptime", "powered by atay"),
    [],
    heading("AI Engineering"),
    field("AI.Agents", "Multi-Agent Systems, LangGraph"),
    field("AI.Retrieval", "RAG, Vector Search"),
    field("AI.Tools", "MCP, Tool Calling"),
    field("AI.Quality", "LLM Evaluation"),
    [],
    heading("Data & Cloud"),
    field("Languages", "Python, SQL"),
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
WIDTH, HEIGHT = 960, 500
THEMES = {
    "dark": dict(bg="#161b22", text="#f0f6fc", key="#ffa657", value="#a5d6ff", dots="#616e7f", comment="#7ee787"),
    "light": dict(bg="#f6f8fa", text="#1f2328", key="#953800", value="#0a3069", dots="#8c959f", comment="#116329"),
}


def text_row(y, spans):
    """One line, pinned to an exact width so any fallback monospace font lines up."""
    length = sum(len(content) for _, content in spans) * 8.7
    body = "".join(f'<tspan class="{css}">{escape(content)}</tspan>' for css, content in spans)
    return f'<text x="428" y="{y}" textLength="{length:.1f}" lengthAdjust="spacingAndGlyphs">{body}</text>'


def render(theme):
    colors = THEMES[theme]
    css = "".join(f".{name}{{fill:{colors[name]}}}" for name in ("text", "key", "value", "dots", "comment"))
    rows = "\n".join(text_row(round(35 + i * 18.5, 1), spans) for i, spans in enumerate(ROWS) if spans)
    portrait = (HERE / f"portrait_{theme}.svgfrag").read_text()
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
        f'role="img" aria-label="Zakariae Benzouitine, AI/Data Engineer">\n'
        f"<style>text{{font-family:ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace}}"
        f".b{{font-weight:700}}{css}</style>\n"
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="14" fill="{colors["bg"]}"/>\n'
        f'<g transform="translate(30 26)">{portrait}</g>\n<g font-size="14.5">\n{rows}\n</g>\n</svg>\n'
    )


if __name__ == "__main__":
    for theme in THEMES:
        (HERE / f"{theme}_mode.svg").write_text(render(theme))
