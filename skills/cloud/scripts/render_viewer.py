"""Render a panel-design exercise viewer from a structured spec.

Inputs are HTML fragments (model-authored). KaTeX renders LaTeX in the browser.
The output is a standalone .html file that follows skills/panel-design/SKILL.md.

The renderer never invents SVG. Step `svg_markup` is opt-in.
"""

from __future__ import annotations

from html import escape
from pathlib import Path
from string import Template


class ViewerTemplate(Template):
    # Use @@name to avoid clashing with KaTeX `$` and `$$` math delimiters
    # that appear in the template's body (script config) and in user content.
    delimiter = "@@"


TEMPLATE_PATH = Path(__file__).resolve().parent / "templates" / "viewer.html.tmpl"

# Default section labels — Swedish, matching mat-d viewers.
DEFAULT_LABELS = {
    "problem": "Problem",
    "intuition": "Intuition",
    "steps": "Steg för steg",
    "callout": "Insikt",
    "formal": "Lösning — som i boken",
    "prob_label": "",  # e.g. "Ö3.4 — Beräkna"
    "theorem_label": "",  # e.g. "Insättningsformeln"
}


def render_viewer(spec: dict) -> str:
    labels = {**DEFAULT_LABELS, **(spec.get("labels") or {})}
    lang = spec.get("lang", "sv")

    title = escape(spec["title"])
    badge = escape(spec.get("badge") or spec.get("topic", ""))
    meta_html = render_meta(spec.get("meta") or default_meta(spec))

    problem_card = render_problem_card(spec.get("problem_html", ""), labels["prob_label"])
    intuition_card = render_intuition_card(spec.get("intuition_html", ""))
    steps_html = render_steps(spec.get("steps") or [])
    callout_card = render_callout_card(spec.get("callout_html", ""))
    formal_box = render_formal_box(
        spec.get("formal_html", ""),
        labels["theorem_label"],
        spec.get("theorem_html", ""),
    )

    tpl = ViewerTemplate(TEMPLATE_PATH.read_text(encoding="utf-8"))
    return tpl.substitute(
        lang=lang,
        title=title,
        badge=badge,
        meta=meta_html,
        problem_label=labels["problem"],
        problem_card=problem_card,
        intuition_label=labels["intuition"],
        intuition_card=intuition_card,
        steps_label=labels["steps"],
        steps=steps_html,
        callout_label=labels["callout"],
        callout=callout_card,
        formal_label=labels["formal"],
        formal=formal_box,
    )


def default_meta(spec: dict) -> list[str]:
    parts = []
    if spec.get("source"):
        parts.append(spec["source"])
    if spec.get("course_name"):
        parts.append(spec["course_name"])
    elif spec.get("course"):
        parts.append(spec["course"].upper())
    if spec.get("week"):
        parts.append(f"Vecka {spec['week']}")
    return parts


def render_meta(parts: list[str]) -> str:
    if not parts:
        return ""
    return "".join(f"<span>{escape(p)}</span>" for p in parts)


def render_problem_card(html: str, prob_label: str) -> str:
    if not html:
        return ""
    label_html = f'<div class="prob-label">{escape(prob_label)}</div>' if prob_label else ""
    return f'<div class="card problem">{label_html}{html}</div>'


def render_intuition_card(html: str) -> str:
    if not html:
        return ""
    return f'<div class="card intuition">{html}</div>'


def render_steps(steps: list[dict]) -> str:
    if not steps:
        return ""
    chunks = []
    for i, step in enumerate(steps, start=1):
        chunks.append(render_step(i, step))
    return "\n".join(chunks)


def render_step(n: int, step: dict) -> str:
    title = escape(step.get("title", ""))
    hint_html = ""
    if step.get("hint"):
        hint_html = f'<div class="step-hint">{escape(step["hint"])}</div>'
    math_html = ""
    if step.get("math"):
        math_html = f'<div class="math-line">$${step["math"]}$$</div>'
    visual_html = render_visual(step)
    return (
        '<div class="card">'
        '<div class="step-grid">'
        f'<div class="step-num">{n}</div>'
        '<div>'
        f'<div class="step-title">{title}</div>'
        f'{hint_html}'
        f'{math_html}'
        f'{visual_html}'
        '</div></div></div>'
    )


def render_visual(step: dict) -> str:
    svg = step.get("svg_markup")
    if not svg:
        return ""
    label = escape(step.get("visual_label") or "Visualisering")
    caption = step.get("caption", "")
    caption_html = f'<div class="visual-caption">{caption}</div>' if caption else ""
    return (
        '<div class="visual-block">'
        f'<div class="visual-label">{label}</div>'
        f'{svg}'
        f'{caption_html}'
        '</div>'
    )


def render_callout_card(html: str) -> str:
    if not html:
        return ""
    icon = (
        '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" style="flex-shrink: 0; margin-top: 2px;">'
        '<circle cx="8" cy="8" r="6"/><line x1="8" y1="5" x2="8" y2="9"/>'
        '<circle cx="8" cy="11.5" r="0.5" fill="currentColor"/></svg>'
    )
    return f'<div class="callout">{icon}<div>{html}</div></div>'


def render_formal_box(formal_html: str, theorem_label: str, theorem_html: str) -> str:
    if not formal_html and not theorem_html:
        return ""
    theorem = ""
    if theorem_html:
        label_html = f'<div class="label">{escape(theorem_label)}</div>' if theorem_label else ""
        theorem = f'<div class="theorem-block">{label_html}{theorem_html}</div>'
    body = f'<div class="proof-body">{formal_html}</div>' if formal_html else ""
    return f'<div class="proof-box">{theorem}{body}</div>'
