#!/usr/bin/env python3
"""
School Panel Generator
Reads YAML course configs and exercise markdown files,
generates a single self-contained HTML panel with a light Brilliant.org-inspired theme.
"""

import os
import json
import re
import shutil
from pathlib import Path
from datetime import datetime
from urllib.parse import quote

import yaml

BASE_DIR = Path(__file__).parent.parent
COURSES_DIR = BASE_DIR / "courses"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "panel.html"
BOOKS_DIR = OUTPUT_DIR / "books"


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------

def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Extract YAML between --- markers, parse with PyYAML, return (dict, body_str)."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("---", 3)
    if end == -1:
        return {}, text
    fm_str = text[3:end].strip()
    body = text[end + 3:].strip()
    data = yaml.safe_load(fm_str) or {}
    return data, body


def load_course_config(config_path: Path) -> dict:
    """Read config.md, parse frontmatter, return dict."""
    content = config_path.read_text(encoding="utf-8")
    config, _ = parse_frontmatter(content)
    return config


def load_exercises(exercises_dir: Path) -> list[dict]:
    """Read all .md files, parse frontmatter + split body into sections."""
    if not exercises_dir.exists():
        return []

    exercises = []
    for f in sorted(exercises_dir.glob("*.md")):
        content = f.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(content)

        sections = {}
        current_section = None
        current_lines = []

        for line in body.split("\n"):
            if line.startswith("## "):
                if current_section:
                    sections[current_section] = "\n".join(current_lines).strip()
                current_section = line[3:].strip()
                current_lines = []
            else:
                current_lines.append(line)

        if current_section:
            sections[current_section] = "\n".join(current_lines).strip()

        # Defaults
        meta.setdefault("type", "recommended")
        # Viewer HTML path — read content to embed inline
        ex_id = meta.get("id") or f.stem
        viewer_filename = f"{ex_id}.html"
        viewer_path = (OUTPUT_DIR / viewer_filename).resolve()
        viewer_content = None
        if viewer_path.exists():
            try:
                viewer_content = viewer_path.read_text(encoding="utf-8")
            except Exception:
                viewer_content = None

        exercises.append({
            "meta": meta,
            "sections": sections,
            "raw_body": body,
            "filename": f.name,
            "viewer": viewer_filename if viewer_content else None,
            "viewer_abs": str(viewer_path) if viewer_content else None,
            "viewer_content": viewer_content,
        })

    return exercises


def discover_courses(base_path: Path) -> list[tuple[dict, list[dict]]]:
    """Scan courses/*/config.md, return list of (config_dict, exercises_list)."""
    results = []
    if not base_path.exists():
        return results

    for course_dir in sorted(base_path.iterdir()):
        if not course_dir.is_dir():
            continue
        config_path = course_dir / "config.md"
        if not config_path.exists():
            continue

        config = load_course_config(config_path)
        config.setdefault("slug", course_dir.name)
        exercises = load_exercises(course_dir / "exercises")
        results.append((config, exercises))

    return results


# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------

def render_css() -> str:
    return """
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
  --bg: #FAFAF8;
  --card: #FFFFFF;
  --card-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 1px 2px rgba(0,0,0,0.06);
  --card-shadow-hover: 0 4px 12px rgba(0,0,0,0.08), 0 2px 4px rgba(0,0,0,0.04);
  --primary: #4F46E5;
  --primary-light: rgba(79,70,229,0.08);
  --secondary: #F59E0B;
  --secondary-light: rgba(245,158,11,0.08);
  --success: #0D9488;
  --success-light: rgba(13,148,136,0.08);
  --danger: #EF4444;
  --danger-light: rgba(239,68,68,0.08);
  --text: #1E1E2E;
  --text-dim: #6B7280;
  --text-faint: #9CA3AF;
  --border: #E5E7EB;
  --radius-sm: 8px;
  --radius: 12px;
  --radius-lg: 16px;
  --font-sans: 'Inter', -apple-system, system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', 'SF Mono', monospace;
  --transition: 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

body {
  font-family: var(--font-sans);
  background: var(--bg);
  color: var(--text);
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

/* Layout */
.app { display: flex; min-height: 100vh; }

/* Sidebar */
.sidebar {
  width: 240px;
  background: var(--card);
  box-shadow: 1px 0 0 var(--border);
  padding: 24px 0;
  flex-shrink: 0;
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
}

.sidebar-title {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--text-faint);
  text-transform: uppercase;
  letter-spacing: 0.6px;
  padding: 0 20px;
  margin-bottom: 8px;
}

.nav-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  text-align: left;
  padding: 10px 20px;
  background: none;
  border: none;
  color: var(--text);
  font-size: 0.9rem;
  font-weight: 400;
  font-family: var(--font-sans);
  cursor: pointer;
  transition: background var(--transition), color var(--transition);
}
.nav-btn:hover { background: var(--primary-light); }
.nav-btn.active {
  background: var(--primary-light);
  color: var(--primary);
  font-weight: 500;
}
.nav-btn .nav-icon { width: 18px; height: 18px; flex-shrink: 0; }
.nav-btn .nav-count {
  margin-left: auto;
  font-size: 0.75rem;
  font-family: var(--font-mono);
  color: var(--text-faint);
}

.sidebar-footer {
  margin-top: auto;
  padding: 16px 20px;
  font-size: 0.75rem;
  color: var(--text-faint);
}

/* Main content */
.main {
  flex: 1;
  padding: 32px 40px;
  max-width: 880px;
}

.course-page { display: none; }
.course-page.active { display: block; }

/* Course header */
.course-name {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 2px;
}
.course-code {
  font-size: 0.9rem;
  color: var(--text-dim);
  font-weight: 400;
}
.course-role {
  display: inline-block;
  font-size: 0.7rem;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  padding: 2px 8px;
  border-radius: 4px;
  margin-left: 8px;
}
.course-role-teaching { background: var(--primary-light); color: var(--primary); }
.course-role-student { background: var(--success-light); color: var(--success); }
.course-header-block { margin-bottom: 28px; }

/* Section headers */
.section-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--text);
  margin: 32px 0 16px;
}
.section-header .section-icon { width: 20px; height: 20px; color: var(--text-dim); }
.section-header .section-count {
  font-size: 0.8rem;
  font-weight: 400;
  color: var(--text-faint);
  margin-left: 4px;
}

/* Countdown boxes */
.countdown-row {
  display: flex;
  gap: 16px;
  margin-bottom: 28px;
  flex-wrap: wrap;
}
.countdown-box {
  background: var(--card);
  box-shadow: var(--card-shadow);
  border-radius: var(--radius);
  padding: 20px 24px;
  min-width: 180px;
  flex: 1;
  transition: box-shadow var(--transition), transform var(--transition);
}
.countdown-box:hover {
  box-shadow: var(--card-shadow-hover);
  transform: translateY(-2px);
}
.countdown-label {
  font-size: 0.8rem;
  font-weight: 400;
  color: var(--text-dim);
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  gap: 6px;
}
.countdown-label .cd-icon { width: 16px; height: 16px; }
.countdown-value {
  font-size: 2rem;
  font-weight: 700;
  font-family: var(--font-mono);
  line-height: 1.1;
}
.countdown-unit {
  font-size: 0.9rem;
  font-weight: 400;
  color: var(--text-dim);
  margin-left: 4px;
}
.countdown-sub {
  font-size: 0.8rem;
  color: var(--text-faint);
  margin-top: 4px;
}

/* Week timeline */
.week-timeline { display: flex; flex-direction: column; gap: 8px; margin-bottom: 32px; }
.week-card {
  background: var(--card);
  box-shadow: var(--card-shadow);
  border-radius: var(--radius-sm);
  padding: 14px 18px;
  display: flex;
  align-items: center;
  gap: 14px;
  transition: box-shadow var(--transition), transform var(--transition);
  border-left: 3px solid transparent;
}
.week-card:hover {
  box-shadow: var(--card-shadow-hover);
  transform: translateY(-2px);
}
.week-card.week-current {
  border-left-color: var(--primary);
  background: linear-gradient(90deg, rgba(79,70,229,0.03) 0%, var(--card) 100%);
}
.week-card.week-past { opacity: 0.5; }
.week-card.week-holiday { opacity: 0.6; }
.week-card.week-holiday .week-topic { font-style: italic; }
.week-card.week-exam { border-left-color: var(--danger); }

.week-badge {
  font-size: 0.75rem;
  font-weight: 600;
  font-family: var(--font-mono);
  background: var(--primary-light);
  color: var(--primary);
  padding: 4px 10px;
  border-radius: 6px;
  white-space: nowrap;
  min-width: 44px;
  text-align: center;
}
.week-card.week-holiday .week-badge { background: var(--bg); color: var(--text-faint); }
.week-card.week-exam .week-badge { background: var(--danger-light); color: var(--danger); }

.week-topic { font-size: 0.9rem; font-weight: 500; color: var(--text); }
.week-dates { font-size: 0.8rem; color: var(--text-faint); margin-left: auto; white-space: nowrap; }

/* Exercise library */
.filter-bar {
  display: flex;
  gap: 6px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}
.filter-pill {
  padding: 5px 14px;
  border-radius: 20px;
  background: var(--card);
  box-shadow: var(--card-shadow);
  color: var(--text-dim);
  font-size: 0.8rem;
  font-weight: 500;
  font-family: var(--font-sans);
  cursor: pointer;
  border: none;
  transition: all var(--transition);
}
.filter-pill:hover { color: var(--primary); box-shadow: var(--card-shadow-hover); }
.filter-pill.active { background: var(--primary); color: #fff; box-shadow: none; }

.exercise-card {
  background: var(--card);
  box-shadow: var(--card-shadow);
  border-radius: var(--radius);
  margin-bottom: 12px;
  overflow: hidden;
  transition: box-shadow var(--transition), transform var(--transition);
}
.exercise-card:hover {
  box-shadow: var(--card-shadow-hover);
  transform: translateY(-2px);
}

.ex-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: 16px 20px;
  cursor: pointer;
  user-select: none;
}
.ex-title { font-size: 1rem; font-weight: 500; color: var(--text); }
.ex-tags { display: flex; gap: 6px; margin-top: 8px; flex-wrap: wrap; }
.ex-tag {
  font-size: 0.7rem;
  font-weight: 500;
  padding: 2px 10px;
  border-radius: 12px;
  font-family: var(--font-mono);
}
.ex-tag-week { background: var(--secondary-light); color: #B45309; }
.ex-tag-topic { background: var(--success-light); color: var(--success); }
.ex-tag-method { background: var(--primary-light); color: var(--primary); }

.ex-toggle {
  color: var(--text-faint);
  font-size: 0.8rem;
  transition: transform var(--transition);
  flex-shrink: 0;
  margin-top: 4px;
  margin-left: 12px;
}
.ex-toggle.open { transform: rotate(90deg); }

.ex-body {
  max-height: 0;
  overflow: hidden;
  transition: max-height 0.35s cubic-bezier(0.4, 0, 0.2, 1);
}
.ex-body.open { max-height: 4000px; }
.ex-body-inner {
  padding: 0 20px 20px;
  border-top: 1px solid var(--border);
}

.ex-body-inner h4 {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--primary);
  margin: 16px 0 8px;
  text-transform: uppercase;
  letter-spacing: 0.3px;
}
.ex-body-inner h4:first-child { margin-top: 12px; }

.ex-body-inner p { font-size: 0.9rem; line-height: 1.7; margin-bottom: 8px; }
.ex-body-inner ul { padding-left: 20px; margin-bottom: 8px; }
.ex-body-inner li { font-size: 0.9rem; line-height: 1.7; margin-bottom: 4px; }
.ex-body-inner strong { font-weight: 600; }

.ex-body-inner .math-block {
  background: var(--bg);
  border-radius: var(--radius-sm);
  padding: 12px 16px;
  margin: 10px 0;
  overflow-x: auto;
}

.ex-body-inner code {
  font-family: var(--font-mono);
  font-size: 0.85em;
  background: var(--bg);
  padding: 1px 6px;
  border-radius: 4px;
}

.ex-body-inner pre {
  background: var(--bg);
  border-radius: var(--radius-sm);
  padding: 12px 16px;
  overflow-x: auto;
  margin: 10px 0;
}
.ex-body-inner pre code { background: none; padding: 0; }

.ex-empty {
  text-align: center;
  padding: 48px 20px;
  color: var(--text-faint);
  font-size: 0.9rem;
}

/* Progress */
.progress-section { margin-bottom: 32px; }
.progress-row {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}
.progress-label {
  font-size: 0.8rem;
  color: var(--text-dim);
  min-width: 140px;
  white-space: nowrap;
}
.progress-track {
  flex: 1;
  height: 5px;
  background: var(--border);
  border-radius: 3px;
  overflow: hidden;
}
.progress-fill {
  height: 100%;
  background: var(--primary);
  border-radius: 3px;
  transition: width 0.4s ease;
}
.progress-count {
  font-size: 0.75rem;
  font-family: var(--font-mono);
  color: var(--text-faint);
  min-width: 20px;
  text-align: right;
}

/* Proof tracker */
.proof-list { display: flex; flex-direction: column; gap: 6px; margin-bottom: 32px; }
.proof-item {
  display: flex;
  align-items: center;
  gap: 12px;
  background: var(--card);
  box-shadow: var(--card-shadow);
  border-radius: var(--radius-sm);
  padding: 12px 16px;
  cursor: pointer;
  user-select: none;
  transition: box-shadow var(--transition), transform var(--transition);
}
.proof-item:hover {
  box-shadow: var(--card-shadow-hover);
  transform: translateY(-1px);
}

.proof-status {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  border: 2px solid var(--border);
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all var(--transition);
}
.proof-status.practicing {
  border-color: var(--secondary);
  background: var(--secondary-light);
}
.proof-status.practicing::after {
  content: '';
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--secondary);
  clip-path: inset(0 50% 0 0);
}
.proof-status.mastered {
  border-color: var(--success);
  background: var(--success);
}
.proof-status.mastered::after {
  content: '';
  width: 10px;
  height: 10px;
  background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolyline points='20 6 9 17 4 12'/%3E%3C/svg%3E") center/contain no-repeat;
}

.proof-name { font-size: 0.9rem; font-weight: 400; color: var(--text); }
.proof-ref {
  font-size: 0.7rem;
  font-family: var(--font-mono);
  background: var(--bg);
  color: var(--text-faint);
  padding: 2px 8px;
  border-radius: 4px;
}
.proof-priority {
  color: var(--secondary);
  margin-left: auto;
  flex-shrink: 0;
}
.proof-priority svg { width: 16px; height: 16px; }

/* Overview page */
.overview-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
  margin-bottom: 32px;
}
.overview-card {
  background: var(--card);
  box-shadow: var(--card-shadow);
  border-radius: var(--radius);
  padding: 24px;
  cursor: pointer;
  transition: box-shadow var(--transition), transform var(--transition);
  display: flex;
  align-items: center;
  gap: 24px;
}
.overview-card:hover {
  box-shadow: var(--card-shadow-hover);
  transform: translateY(-2px);
}
.overview-stat {
  font-size: 2rem;
  font-weight: 700;
  font-family: var(--font-mono);
  color: var(--primary);
  min-width: 48px;
  text-align: center;
}
.overview-info { flex: 1; }
.overview-name { font-size: 1rem; font-weight: 500; color: var(--text); }
.overview-meta { font-size: 0.8rem; color: var(--text-faint); margin-top: 2px; }

/* KaTeX overrides */
.katex { font-size: 1em; }
.katex-display { margin: 0; }

/* ===== Expandable week cards ===== */
.week-card { flex-direction: column; align-items: stretch; padding: 0; overflow: hidden; }
.week-summary {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 18px;
  cursor: pointer;
  user-select: none;
  transition: background var(--transition);
}
.week-summary:hover { background: rgba(79,70,229,0.03); }
.week-summary-static { cursor: default; }
.week-summary-static:hover { background: transparent; }
.week-exs-count {
  font-size: 0.75rem;
  font-family: var(--font-mono);
  color: var(--text-faint);
  background: var(--bg);
  padding: 2px 8px;
  border-radius: 10px;
}
.week-toggle {
  width: 16px; height: 16px;
  color: var(--text-faint);
  transition: transform var(--transition);
  flex-shrink: 0;
  margin-left: 4px;
}
.week-toggle.open { transform: rotate(90deg); }
.week-details {
  max-height: 0;
  overflow: hidden;
  transition: max-height 0.35s cubic-bezier(0.4,0,0.2,1);
  background: rgba(79,70,229,0.02);
  border-top: 1px solid var(--border);
}
.week-details.open { max-height: 4000px; }
.week-type-group { padding: 14px 18px 12px; }
.week-type-group + .week-type-group { border-top: 1px dashed var(--border); }
.week-type-label {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-bottom: 10px;
}
.week-type-label.type-demo { color: #B45309; }
.week-type-label.type-recommended { color: var(--primary); }
.week-type-label.type-practice { color: var(--success); }
.week-type-label.type-own { color: #6366F1; }
.week-type-label.type-past-exam { color: var(--danger); }
.week-type-label.type-theory { color: #7C3AED; }
.week-type-label.type-proof { color: var(--danger); }
.week-type-count {
  font-size: 0.68rem;
  font-family: var(--font-mono);
  color: var(--text-faint);
  background: var(--bg);
  padding: 1px 6px;
  border-radius: 8px;
}
.week-type-items { display: flex; flex-direction: column; gap: 4px; }
.week-ex-row {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 10px;
  border-radius: 6px;
  font-size: 0.875rem;
  transition: background var(--transition);
}
.week-ex-row:hover { background: var(--card); }
.week-ex-title { flex: 1; color: var(--text); font-weight: 500; min-width: 0; overflow: hidden; text-overflow: ellipsis; }
.week-ex-source {
  font-size: 0.72rem;
  font-family: var(--font-mono);
  color: var(--text-faint);
  white-space: nowrap;
}
.week-ex-verified { color: var(--success); font-size: 0.9rem; }
.week-ex-verified.partial { color: var(--secondary); }
.week-ex-actions { display: flex; gap: 6px; flex-shrink: 0; }
.week-notes {
  padding: 12px 18px;
  font-size: 0.85rem;
  color: var(--text-dim);
  background: var(--secondary-light);
  border-top: 1px solid var(--border);
  font-style: italic;
}

/* Session day sub-groups within a week */
.week-session-group {
  border-top: 1px solid var(--border);
}
.week-session-group:first-child { border-top: none; }
.week-session-header {
  padding: 10px 18px 4px;
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.03em;
  color: var(--primary);
  background: var(--primary-light);
  text-transform: uppercase;
}

/* Demo exercise highlight */
.week-ex-row.week-ex-demo {
  background: rgba(79,70,229,0.06);
  border-left: 3px solid var(--primary);
  padding-left: 15px;
}
.week-ex-demo-tag {
  font-size: 0.65rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: white;
  background: var(--primary);
  padding: 1px 6px;
  border-radius: 4px;
  flex-shrink: 0;
  align-self: center;
}

/* ===== Inline exercise buttons ===== */
.ex-inline-btn {
  font-size: 0.75rem;
  font-weight: 500;
  padding: 4px 10px;
  border-radius: 6px;
  border: 1px solid var(--border);
  background: var(--card);
  color: var(--text-dim);
  cursor: pointer;
  text-decoration: none;
  font-family: var(--font-sans);
  transition: all var(--transition);
  white-space: nowrap;
}
.ex-inline-btn:hover { border-color: var(--primary); color: var(--primary); }
.ex-inline-btn.primary {
  background: var(--primary);
  color: #fff;
  border-color: var(--primary);
}
.ex-inline-btn.primary:hover {
  background: #4338CA;
  border-color: #4338CA;
  color: #fff;
}

/* ===== Controls bar (search, sort, clear) ===== */
.controls-bar {
  display: flex;
  gap: 10px;
  align-items: center;
  margin-bottom: 14px;
  flex-wrap: wrap;
}
.search-wrap {
  position: relative;
  flex: 1;
  min-width: 220px;
}
.search-icon {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 16px;
  height: 16px;
  color: var(--text-faint);
  pointer-events: none;
}
.search-input {
  width: 100%;
  padding: 9px 14px 9px 36px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  font-family: var(--font-sans);
  font-size: 0.875rem;
  background: var(--card);
  color: var(--text);
  transition: border var(--transition), box-shadow var(--transition);
}
.search-input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(79,70,229,0.1);
}
.sort-select {
  padding: 9px 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  font-family: var(--font-sans);
  font-size: 0.85rem;
  background: var(--card);
  color: var(--text-dim);
  cursor: pointer;
}
.clear-btn {
  padding: 9px 14px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  background: var(--card);
  color: var(--text-dim);
  font-size: 0.8rem;
  font-weight: 500;
  cursor: pointer;
  font-family: var(--font-sans);
  transition: all var(--transition);
}
.clear-btn:hover { color: var(--danger); border-color: var(--danger); }

/* ===== Multi-select filter groups ===== */
.filter-groups {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 16px;
  padding: 12px 14px;
  background: var(--card);
  border-radius: var(--radius-sm);
  box-shadow: var(--card-shadow);
}
.filter-group {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}
.filter-group-label {
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--text-faint);
  min-width: 58px;
}
.filter-pills {
  display: flex;
  gap: 5px;
  flex-wrap: wrap;
  flex: 1;
}
.filter-pill {
  padding: 4px 11px;
  border-radius: 14px;
  background: var(--bg);
  color: var(--text-dim);
  font-size: 0.78rem;
  font-weight: 500;
  font-family: var(--font-sans);
  cursor: pointer;
  border: 1px solid transparent;
  transition: all var(--transition);
}
.filter-pill:hover { color: var(--primary); border-color: var(--primary); }
.filter-pill.active {
  background: var(--primary);
  color: #fff;
  border-color: var(--primary);
}

.match-count {
  font-size: 0.75rem;
  color: var(--text-faint);
  margin-bottom: 10px;
  min-height: 16px;
}

/* ===== Exercise card header with actions ===== */
.ex-header { align-items: center; }
.ex-header-main { flex: 1; min-width: 0; }
.ex-header-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-shrink: 0;
  margin-left: 12px;
}
.ex-header-actions .ex-toggle { margin: 0; margin-left: 0; }

.ex-tag-type {
  background: var(--primary-light);
  color: var(--primary);
}
.ex-tag-type.type-demo { background: rgba(245,158,11,0.12); color: #B45309; }
.ex-tag-type.type-recommended { background: var(--primary-light); color: var(--primary); }
.ex-tag-type.type-practice { background: var(--success-light); color: var(--success); }
.ex-tag-type.type-own { background: rgba(99,102,241,0.10); color: #6366F1; }
.ex-tag-type.type-past-exam { background: var(--danger-light); color: var(--danger); }
.ex-tag-type.type-theory { background: rgba(124,58,237,0.10); color: #7C3AED; }

.ex-tag-verified { background: var(--success-light); color: var(--success); }
.ex-tag-partial { background: rgba(245,158,11,0.12); color: #B45309; }

.ex-source-line {
  font-size: 0.75rem;
  color: var(--text-faint);
  font-family: var(--font-mono);
  margin: 12px 0 4px;
}

.exercise-card.highlight-jump {
  box-shadow: 0 0 0 3px var(--primary), var(--card-shadow-hover);
}

/* Inline viewer modal */
.viewer-modal {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(15,23,42,0.55);
  z-index: 10000;
  align-items: center;
  justify-content: center;
  padding: 24px;
}
.viewer-modal.open { display: flex; }
.viewer-modal-dialog {
  position: relative;
  width: min(1100px, 100%);
  height: calc(100vh - 48px);
  background: #FAFAF8;
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(0,0,0,0.3);
}
.viewer-modal-close {
  position: absolute;
  top: 14px;
  right: 14px;
  z-index: 10;
  width: 36px;
  height: 36px;
  border: none;
  background: rgba(255,255,255,0.92);
  border-radius: 50%;
  cursor: pointer;
  font-size: 22px;
  line-height: 1;
  color: #374151;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 1px 4px rgba(0,0,0,0.1);
  transition: background 0.15s;
}
.viewer-modal-close:hover { background: white; color: #111; }
.viewer-modal iframe {
  width: 100%;
  height: 100%;
  border: none;
  display: block;
  background: #FAFAF8;
}

/* Planned badge on future weeks */
.week-exs-count.planned {
  background: rgba(245,158,11,0.12);
  color: #B45309;
}
.week-plan-refs {
  font-size: 0.875rem;
  color: var(--text-dim);
  background: var(--card);
  border-radius: 6px;
  padding: 10px 14px;
  border: 1px dashed var(--border);
  font-family: var(--font-mono);
}

/* Proof tracker: clickable name, status button, viewer badge */
.proof-status {
  padding: 0;
  background: transparent;
  border: 2px solid var(--border);
  cursor: pointer;
  outline: none;
}
.proof-status:hover { border-color: var(--primary); }
.proof-item { gap: 10px; }
.proof-item:hover { background: var(--card); }
.proof-name.proof-link {
  color: var(--text);
  text-decoration: none;
  flex: 1;
  cursor: pointer;
  transition: color var(--transition);
}
.proof-name.proof-link:hover { color: var(--primary); text-decoration: underline; }
.proof-name.proof-no-link { flex: 1; color: var(--text-dim); font-style: italic; }
.proof-viewer-badge {
  font-size: 0.68rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  padding: 3px 8px;
  border-radius: 10px;
  background: var(--primary-light);
  color: var(--primary);
  flex-shrink: 0;
}
.proof-viewer-badge.muted {
  background: var(--bg);
  color: var(--text-faint);
}

/* Book reader widget */
.book-reader {
  background: var(--card);
  border-radius: var(--radius);
  box-shadow: var(--card-shadow);
  padding: 0;
  overflow: hidden;
  transition: box-shadow var(--transition);
}
.book-reader:hover { box-shadow: var(--card-shadow-hover); }
.book-reader summary {
  list-style: none;
  cursor: pointer;
  padding: 16px 20px;
  display: flex;
  align-items: center;
  gap: 14px;
  user-select: none;
}
.book-reader summary::-webkit-details-marker { display: none; }
.book-reader summary::marker { content: ''; }
.book-reader-title {
  font-size: 1rem;
  font-weight: 600;
  color: var(--text);
  flex: 1;
  min-width: 0;
}
.book-reader-meta {
  font-size: 0.8rem;
  color: var(--text-dim);
  font-weight: 400;
  margin-top: 2px;
}
.book-reader-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}
.book-reader-link {
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  padding: 4px 10px;
  border-radius: 10px;
  background: var(--primary-light);
  color: var(--primary);
  text-decoration: none;
  transition: background var(--transition);
}
.book-reader-link:hover { background: var(--primary); color: white; }
.book-reader-chevron {
  width: 16px;
  height: 16px;
  color: var(--text-dim);
  transition: transform var(--transition);
}
.book-reader[open] .book-reader-chevron { transform: rotate(90deg); }
.book-reader-frame-wrap {
  border-top: 1px solid var(--border);
  background: #FAFAF8;
  height: 900px;
  position: relative;
}
.book-reader-frame {
  width: 100%;
  height: 100%;
  border: none;
  display: block;
  background: #FAFAF8;
}
.book-reader-missing {
  padding: 16px 20px;
  font-size: 0.85rem;
  color: var(--text-dim);
  font-style: italic;
}

/* Materials shelf */
.materials-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 12px;
}
.material-card {
  background: var(--card);
  border-radius: var(--radius);
  box-shadow: var(--card-shadow);
  padding: 14px 16px;
  display: flex;
  align-items: flex-start;
  gap: 12px;
  text-decoration: none;
  color: inherit;
  transition: transform var(--transition), box-shadow var(--transition);
}
.material-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--card-shadow-hover);
}
.material-card-icon {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: var(--primary-light);
  color: var(--primary);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.material-card-icon svg { width: 18px; height: 18px; }
.material-card.cat-assignment .material-card-icon { background: var(--secondary-light); color: var(--secondary); }
.material-card.cat-syllabus .material-card-icon { background: var(--success-light); color: var(--success); }
.material-card.cat-exam .material-card-icon { background: rgba(239,68,68,0.08); color: var(--danger); }
.material-card-body { min-width: 0; flex: 1; }
.material-card-title {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--text);
  line-height: 1.3;
  word-break: break-word;
}
.material-card-note {
  font-size: 0.75rem;
  color: var(--text-dim);
  margin-top: 4px;
}
.material-card-missing {
  font-size: 0.7rem;
  color: var(--danger);
  margin-top: 4px;
  font-style: italic;
}

/* Old exams */
.old-exams-table {
  background: var(--card);
  border-radius: var(--radius);
  box-shadow: var(--card-shadow);
  overflow: hidden;
}
.old-exam-row {
  display: grid;
  grid-template-columns: auto 1fr auto auto;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  border-bottom: 1px solid var(--border);
  transition: background var(--transition);
}
.old-exam-row:last-child { border-bottom: none; }
.old-exam-row:hover { background: var(--bg); }
.old-exam-status {
  width: 18px;
  height: 18px;
  border-radius: 50%;
  border: 2px solid var(--border);
  background: transparent;
  cursor: pointer;
  padding: 0;
  outline: none;
  flex-shrink: 0;
  transition: border-color var(--transition), background var(--transition);
}
.old-exam-status:hover { border-color: var(--primary); }
.old-exam-status[data-status="attempted"] {
  border-color: var(--secondary);
  background: var(--secondary);
}
.old-exam-status[data-status="done"] {
  border-color: var(--success);
  background: var(--success);
}
.old-exam-date {
  font-family: var(--font-mono);
  font-size: 0.85rem;
  color: var(--text);
  font-weight: 500;
}
.old-exam-meta {
  font-size: 0.75rem;
  color: var(--text-dim);
  margin-top: 2px;
}
.old-exam-link {
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  padding: 4px 10px;
  border-radius: 10px;
  text-decoration: none;
  transition: background var(--transition);
}
.old-exam-link.problems {
  background: var(--primary-light);
  color: var(--primary);
}
.old-exam-link.problems:hover { background: var(--primary); color: white; }
.old-exam-link.solutions {
  background: var(--bg);
  color: var(--text-dim);
  border: 1px solid var(--border);
}
.old-exam-link.solutions:hover { color: var(--text); }
.old-exam-link.muted {
  color: var(--text-faint);
  background: transparent;
  pointer-events: none;
  border-color: transparent;
}

/* Study plan */
.study-plan {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.study-plan-summary {
  font-size: 0.85rem;
  color: var(--text-dim);
  padding: 0 4px;
}
.study-plan-summary strong { color: var(--text); }
.study-plan-recommended {
  background: var(--card);
  border-radius: var(--radius);
  box-shadow: var(--card-shadow);
  padding: 16px 18px;
  border-left: 3px solid var(--secondary);
  display: flex;
  align-items: center;
  gap: 14px;
}
.study-plan-recommended-label {
  font-size: 0.7rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--secondary);
}
.study-plan-recommended-title {
  font-size: 1rem;
  font-weight: 600;
  color: var(--text);
  margin-top: 4px;
}
.study-plan-recommended-meta {
  font-size: 0.75rem;
  color: var(--text-dim);
  margin-top: 2px;
}
.study-plan-recommended-body { flex: 1; min-width: 0; }
.study-plan-list {
  background: var(--card);
  border-radius: var(--radius);
  box-shadow: var(--card-shadow);
  overflow: hidden;
}
.study-item {
  display: grid;
  grid-template-columns: auto 1fr auto auto;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  border-bottom: 1px solid var(--border);
  cursor: pointer;
  transition: background var(--transition);
}
.study-item:last-child { border-bottom: none; }
.study-item:hover { background: var(--bg); }
.study-item.recommended {
  background: var(--secondary-light);
}
.study-item-status {
  width: 18px;
  height: 18px;
  border-radius: 50%;
  border: 2px solid var(--border);
  background: transparent;
  cursor: pointer;
  padding: 0;
  outline: none;
  flex-shrink: 0;
  transition: border-color var(--transition), background var(--transition);
}
.study-item-status:hover { border-color: var(--primary); }
.study-item-status[data-status="studying"] {
  border-color: var(--secondary);
  background: var(--secondary);
}
.study-item-status[data-status="understood"] {
  border-color: var(--success);
  background: var(--success);
}
.study-item-main { min-width: 0; }
.study-item-title {
  font-size: 0.95rem;
  font-weight: 500;
  color: var(--text);
  line-height: 1.3;
}
.study-item-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 6px 10px;
  margin-top: 4px;
  font-size: 0.72rem;
  color: var(--text-dim);
}
.study-item-tag {
  padding: 1px 7px;
  border-radius: 8px;
  background: var(--bg);
  color: var(--text-dim);
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  font-size: 0.65rem;
}
.study-item-tag.t-proof { background: var(--primary-light); color: var(--primary); }
.study-item-tag.t-method { background: var(--secondary-light); color: #B45309; }
.study-item-tag.t-concept { background: var(--success-light); color: var(--success); }
.study-item-tag.t-technique { background: rgba(148,163,184,0.15); color: #475569; }
.study-item-relevance {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
  flex-shrink: 0;
}
.study-item-relevance-bar {
  width: 70px;
  height: 4px;
  border-radius: 999px;
  background: var(--border);
  overflow: hidden;
}
.study-item-relevance-fill {
  height: 100%;
  background: var(--primary);
  border-radius: 999px;
}
.study-item-relevance-label {
  font-size: 0.7rem;
  color: var(--text-dim);
  font-family: var(--font-mono);
}
.study-item-chevron {
  width: 14px;
  height: 14px;
  color: var(--text-faint);
  transition: transform var(--transition);
}
.study-item.expanded .study-item-chevron { transform: rotate(90deg); }
.study-item-details {
  grid-column: 1 / -1;
  padding-top: 10px;
  border-top: 1px dashed var(--border);
  margin-top: 4px;
  font-size: 0.8rem;
  color: var(--text-dim);
  display: none;
}
.study-item.expanded .study-item-details { display: block; }
.study-item-details strong { color: var(--text); font-weight: 600; }
.study-item-appearances {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  margin-top: 6px;
}
.study-item-appearance {
  font-family: var(--font-mono);
  font-size: 0.7rem;
  padding: 2px 6px;
  border-radius: 6px;
  background: var(--bg);
  color: var(--text-dim);
}

/* Per-week reading and slides (inside week-details) */
.week-reading {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 14px;
  padding: 8px 0 4px;
  font-size: 0.85rem;
}
.week-reading-label {
  text-transform: uppercase;
  letter-spacing: 0.06em;
  font-size: 0.7rem;
  font-weight: 600;
  color: var(--text-faint);
}
.week-reading-book {
  color: var(--text);
  font-weight: 500;
}
.week-reading-slide {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px 8px;
  border-radius: 8px;
  background: var(--primary-light);
  color: var(--primary);
  text-decoration: none;
  font-size: 0.75rem;
  font-weight: 600;
  transition: background var(--transition);
}
.week-reading-slide:hover { background: var(--primary); color: white; }
.week-reading-slide.muted { background: var(--bg); color: var(--text-faint); pointer-events: none; }
"""


# ---------------------------------------------------------------------------
# SVG Icons
# ---------------------------------------------------------------------------

def render_svg_symbols() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" style="display:none">
  <symbol id="icon-clock" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="12" cy="12" r="10"/>
    <polyline points="12 6 12 12 16 14"/>
  </symbol>
  <symbol id="icon-calendar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <rect x="3" y="4" width="18" height="18" rx="2"/>
    <line x1="16" y1="2" x2="16" y2="6"/>
    <line x1="8" y1="2" x2="8" y2="6"/>
    <line x1="3" y1="10" x2="21" y2="10"/>
  </symbol>
  <symbol id="icon-book" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M4 19.5A2.5 2.5 0 016.5 17H20"/>
    <path d="M4 4.5A2.5 2.5 0 016.5 2H20v20H6.5A2.5 2.5 0 014 19.5v-15z"/>
  </symbol>
  <symbol id="icon-chart" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <rect x="3" y="12" width="4" height="9" rx="1"/>
    <rect x="10" y="7" width="4" height="14" rx="1"/>
    <rect x="17" y="3" width="4" height="18" rx="1"/>
  </symbol>
  <symbol id="icon-shield" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M12 2l7 4v5c0 5.25-3.5 9.74-7 11-3.5-1.26-7-5.75-7-11V6l7-4z"/>
    <polyline points="9 12 11 14 15 10"/>
  </symbol>
  <symbol id="icon-overview" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <rect x="3" y="3" width="7" height="7" rx="1"/>
    <rect x="14" y="3" width="7" height="7" rx="1"/>
    <rect x="3" y="14" width="7" height="7" rx="1"/>
    <rect x="14" y="14" width="7" height="7" rx="1"/>
  </symbol>
  <symbol id="icon-star" viewBox="0 0 24 24" fill="currentColor" stroke="none">
    <path d="M12 2l3.09 6.26L22 9.27l-5 4.87L18.18 22 12 18.56 5.82 22 7 14.14l-5-4.87 6.91-1.01L12 2z"/>
  </symbol>
  <symbol id="icon-file" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/>
    <polyline points="14 2 14 8 20 8"/>
  </symbol>
  <symbol id="icon-exam" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <rect x="4" y="3" width="16" height="18" rx="2"/>
    <line x1="8" y1="8" x2="16" y2="8"/>
    <line x1="8" y1="12" x2="16" y2="12"/>
    <line x1="8" y1="16" x2="13" y2="16"/>
  </symbol>
  <symbol id="icon-slides" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <rect x="3" y="4" width="18" height="12" rx="2"/>
    <line x1="8" y1="20" x2="16" y2="20"/>
    <line x1="12" y1="16" x2="12" y2="20"/>
  </symbol>
  <symbol id="icon-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <polyline points="9 18 15 12 9 6"/>
  </symbol>
</svg>"""


# ---------------------------------------------------------------------------
# Renderers
# ---------------------------------------------------------------------------

def render_countdowns(course: dict) -> str:
    """Countdown boxes for exam and next session."""
    slug = course.get("slug", "")
    exam = course.get("exam", {})
    schedule = course.get("schedule", [])
    period = course.get("period", {})

    exam_date = exam.get("date", "") if isinstance(exam, dict) else ""
    period_start = period.get("start", "") if isinstance(period, dict) else ""
    period_end = period.get("end", "") if isinstance(period, dict) else ""

    schedule_json = json.dumps(schedule, ensure_ascii=False)

    html = f'<div class="countdown-row" data-exam-date="{exam_date}" data-schedule=\'{schedule_json}\' data-period-start="{period_start}" data-period-end="{period_end}" data-slug="{slug}">'

    # Exam countdown placeholder
    if exam_date:
        exam_duration = exam.get("duration", "") if isinstance(exam, dict) else ""
        html += f"""<div class="countdown-box" id="cd-exam-{slug}">
  <div class="countdown-label"><svg class="cd-icon"><use href="#icon-clock"/></svg>Exam</div>
  <div class="countdown-value"><span class="cd-exam-num">--</span><span class="countdown-unit">days</span></div>
  <div class="countdown-sub">{exam_date}{' / ' + exam_duration if exam_duration else ''}</div>
</div>"""

    # Next session placeholder
    if schedule:
        html += f"""<div class="countdown-box" id="cd-next-{slug}">
  <div class="countdown-label"><svg class="cd-icon"><use href="#icon-calendar"/></svg>Next session</div>
  <div class="countdown-value"><span class="cd-next-day">--</span></div>
  <div class="countdown-sub cd-next-detail"></div>
</div>"""

    html += '</div>'
    return html


TYPE_ORDER = ["demo", "recommended", "practice", "own", "past-exam", "theory"]
TYPE_LABELS = {
    "demo": "Demo",
    "recommended": "Recommended",
    "practice": "Practice",
    "own": "Own",
    "past-exam": "Past exam",
    "theory": "Theory",
}


def _group_by_type(exs: list[dict]) -> dict:
    """Group exercises by their type field."""
    groups: dict = {}
    for ex in exs:
        t = ex["meta"].get("type", "recommended")
        groups.setdefault(t, []).append(ex)
    return groups


def _sorted_types(groups: dict) -> list[str]:
    """Return types in a predictable display order."""
    ordered = [t for t in TYPE_ORDER if t in groups]
    extras = sorted(k for k in groups if k not in TYPE_ORDER)
    return ordered + extras


def render_week_cards(course: dict, exercises: list[dict]) -> str:
    """Expandable weekly schedule. Each week shows its exercises grouped by type,
    plus any relevant proofs, each linking to the rich viewer page in output/."""
    topics = course.get("topics", [])
    if not topics:
        return ""

    slug = course.get("slug", "")
    # Index exercises by week
    week_index: dict = {}
    for ex in exercises:
        w = ex["meta"].get("week")
        if w is not None:
            week_index.setdefault(w, []).append(ex)

    html = '<div class="section-header"><svg class="section-icon"><use href="#icon-calendar"/></svg>Schedule<span class="section-count">click a week to expand</span></div>'
    html += f'<div class="week-timeline" data-course-slug="{slug}">'

    for t in topics:
        week = t.get("week", "")
        name = t.get("name", "")
        dates = t.get("dates", "")
        is_holiday = t.get("holiday", False)
        is_exam = t.get("exam_week", False)

        week_exs = week_index.get(week, [])
        # Look up plan (for both weeks with exercises and those without)
        weekly_plans = course.get("weekly_plans", {}) or {}
        plan = weekly_plans.get(week, {}) if isinstance(weekly_plans, dict) else {}
        has_plan = bool(plan) and not is_holiday
        has_exercises = len(week_exs) > 0
        # Holiday/exam weeks only expand if they have meaningful plan info
        has_content = has_exercises or has_plan

        extra_cls = ""
        if is_holiday:
            extra_cls = " week-holiday"
        elif is_exam:
            extra_cls = " week-exam"
        if has_content:
            extra_cls += " has-content"

        wid = f"{slug}-week-{week}"

        html += f'<div class="week-card{extra_cls}" data-week="{week}">'

        # Clickable summary row
        if has_content:
            html += f'<div class="week-summary" onclick="toggleWeek(\'{wid}\')">'
        else:
            html += '<div class="week-summary week-summary-static">'
        html += f'<span class="week-badge">W{week}</span>'
        html += f'<span class="week-topic">{name}</span>'
        if has_exercises:
            html += f'<span class="week-exs-count">{len(week_exs)} exercise{"s" if len(week_exs) != 1 else ""}</span>'
        elif has_plan:
            html += '<span class="week-exs-count planned">planned</span>'
        html += f'<span class="week-dates">{dates}</span>'
        if has_content:
            html += f'<svg class="week-toggle" id="week-toggle-{wid}"><use href="#icon-chevron"/></svg>'
        html += '</div>'

        # Expanded details
        if has_content:
            html += f'<div class="week-details" id="week-details-{wid}">'

            # Reading + slides line, shown whenever the plan has them, regardless of exercises
            if isinstance(plan, dict):
                book_ref = plan.get("book", "")
                slides_list = plan.get("slides", []) or []
                if book_ref or slides_list:
                    html += '<div class="week-type-group">'
                    if book_ref:
                        html += '<div class="week-reading">'
                        html += '<span class="week-reading-label">Reading</span>'
                        html += f'<span class="week-reading-book">{book_ref}</span>'
                        html += '</div>'
                    if slides_list:
                        html += '<div class="week-reading">'
                        html += '<span class="week-reading-label">Slides</span>'
                        for s in slides_list:
                            url = _stage_file(slug, s, "slides")
                            label = Path(s).stem
                            if url:
                                html += f'<a class="week-reading-slide" href="{url}" target="_blank" rel="noopener"><svg width="12" height="12"><use href="#icon-slides"/></svg>{label}</a>'
                            else:
                                html += f'<span class="week-reading-slide muted" title="missing: {s}">{label}</span>'
                        html += '</div>'
                    html += '</div>'

            # If we have no materialized exercises but we do have a plan, render the plan first
            if not has_exercises and has_plan:
                demo_refs = plan.get("demo", []) if isinstance(plan, dict) else []
                rec_text = plan.get("recommended", "") if isinstance(plan, dict) else ""
                if demo_refs:
                    html += '<div class="week-type-group">'
                    html += f'<div class="week-type-label type-demo">Demo <span class="week-type-count">{len(demo_refs)}</span></div>'
                    html += '<div class="week-type-items">'
                    for r in demo_refs:
                        html += f'<div class="week-ex-row"><span class="week-ex-title">{r}</span><span class="week-ex-source">planned</span></div>'
                    html += '</div></div>'
                if rec_text:
                    html += '<div class="week-type-group">'
                    html += '<div class="week-type-label type-recommended">Recommended</div>'
                    html += f'<div class="week-plan-refs">{rec_text}</div>'
                    html += '</div>'

            # Build demo reference set from weekly_plans.demo for this week
            plan_demo_refs = set()
            if isinstance(plan, dict):
                for ref in plan.get("demo", []):
                    plan_demo_refs.add(ref.lower().strip())

            def _is_demo(ex):
                """Check if exercise type is demo or title/source matches a plan demo ref."""
                if ex["meta"].get("type") == "demo":
                    return True
                if not plan_demo_refs:
                    return False
                title = ex["meta"].get("title", "").lower()
                source = ex["meta"].get("source", "").lower()
                for ref in plan_demo_refs:
                    if ref in title or ref in source:
                        return True
                return False

            # Group exercises by session date
            schedule = course.get("schedule", [])
            day_map = {"Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3, "Fri": 4, "Sat": 5, "Sun": 6}
            sched_days = [(s.get("day", ""), s.get("time", ""), s.get("type", "")) for s in schedule]

            date_groups: dict = {}
            for ex in week_exs:
                d = ex["meta"].get("date", "")
                date_groups.setdefault(d, []).append(ex)

            # Sort date groups chronologically
            sorted_dates = sorted(date_groups.keys())

            for date_str in sorted_dates:
                day_exs = date_groups[date_str]
                # Determine day-of-week label from date
                day_label = ""
                sched_time = ""
                try:
                    dt = datetime.strptime(date_str, "%Y-%m-%d")
                    weekday_num = dt.weekday()
                    day_names_sv = ["Mån", "Tis", "Ons", "Tor", "Fre", "Lör", "Sön"]
                    day_label = day_names_sv[weekday_num]
                    # Match to schedule entry
                    for sd, st, stype in sched_days:
                        if day_map.get(sd) == weekday_num:
                            sched_time = st
                            break
                    # Format nicely: "Ons 15 apr · 08:00-09:45"
                    month_sv = ["jan", "feb", "mar", "apr", "maj", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]
                    day_label = f"{day_label} {dt.day} {month_sv[dt.month - 1]}"
                    if sched_time:
                        day_label += f" · {sched_time}"
                except (ValueError, IndexError):
                    day_label = date_str

                # Split into demo and non-demo
                demos = [ex for ex in day_exs if _is_demo(ex)]
                non_demos = [ex for ex in day_exs if not _is_demo(ex)]

                html += f'<div class="week-session-group">'
                html += f'<div class="week-session-header">{day_label}</div>'

                def _render_ex_row(ex, is_demo_ex=False):
                    row = ""
                    title = ex["meta"].get("title", ex["meta"].get("id", "Exercise"))
                    ex_id = ex["meta"].get("id", "")
                    viewer = ex.get("viewer")
                    source = ex["meta"].get("source", "")
                    verified = ex["meta"].get("verified_against_answer_key")
                    demo_cls = " week-ex-demo" if is_demo_ex else ""
                    row += f'<div class="week-ex-row{demo_cls}">'
                    if is_demo_ex:
                        row += '<span class="week-ex-demo-tag">DEMO</span>'
                    row += f'<span class="week-ex-title">{title}</span>'
                    if source:
                        row += f'<span class="week-ex-source">{source}</span>'
                    if verified is True:
                        row += '<span class="week-ex-verified" title="Verified against answer key">&#10003;</span>'
                    elif isinstance(verified, str):
                        row += f'<span class="week-ex-verified partial" title="{verified}">&#9888;</span>'
                    row += '<span class="week-ex-actions">'
                    if ex_id:
                        row += f'<button class="ex-inline-btn" onclick="jumpToExercise(\'{slug}\', \'{ex_id}\')" title="Scroll to details in library">Summary</button>'
                    if viewer:
                        v_id = f"ex-{ex_id}" if ex_id else f"ex-{slug}-wk"
                        row += (
                            f'<a class="ex-inline-btn primary" href="#" '
                            f'data-viewer-id="{v_id}" '
                            f'onclick="return openViewer(event, this)" '
                            f'title="Open full illustrated solution">View full</a>'
                        )
                    row += '</span>'
                    row += '</div>'
                    return row

                # Demos first (highlighted)
                if demos:
                    html += '<div class="week-type-group">'
                    html += f'<div class="week-type-label type-demo">Demo <span class="week-type-count">{len(demos)}</span></div>'
                    html += '<div class="week-type-items">'
                    for ex in demos:
                        html += _render_ex_row(ex, is_demo_ex=True)
                    html += '</div></div>'

                # Non-demo exercises grouped by type
                if non_demos:
                    nd_groups = _group_by_type(non_demos)
                    for t_key in _sorted_types(nd_groups):
                        label = TYPE_LABELS.get(t_key, t_key.capitalize())
                        type_cls = f"type-{t_key}"
                        html += f'<div class="week-type-group">'
                        html += f'<div class="week-type-label {type_cls}">{label} <span class="week-type-count">{len(nd_groups[t_key])}</span></div>'
                        html += '<div class="week-type-items">'
                        for ex in nd_groups[t_key]:
                            html += _render_ex_row(ex)
                        html += '</div></div>'

                html += '</div>'

            # Relevant proofs for this course (optional weekly_plans.proofs)
            plan_proofs = plan.get("proofs", []) if isinstance(plan, dict) else []
            if plan_proofs:
                html += '<div class="week-type-group">'
                html += '<div class="week-type-label type-proof">Relevant proofs</div>'
                html += '<div class="week-type-items">'
                for p in plan_proofs:
                    html += f'<div class="week-ex-row"><span class="week-ex-title">{p}</span></div>'
                html += '</div></div>'

            # Free-form notes
            notes = plan.get("notes", "") if isinstance(plan, dict) else ""
            if notes:
                html += f'<div class="week-notes">{notes}</div>'

            html += '</div>'

        html += '</div>'

    html += '</div>'
    return html


def render_exercise_library(course: dict, exercises: list[dict]) -> str:
    """Filterable, searchable, sortable exercise cards with viewer links."""
    slug = course.get("slug", "")

    # Collect filters
    weeks = sorted({ex["meta"].get("week", 0) for ex in exercises if ex["meta"].get("week")})
    topics = sorted({ex["meta"].get("topic", "") for ex in exercises if ex["meta"].get("topic")})
    # Ordered types
    type_set = {ex["meta"].get("type", "recommended") for ex in exercises}
    types = [t for t in TYPE_ORDER if t in type_set] + sorted(t for t in type_set if t not in TYPE_ORDER)

    html = f'<div class="section-header"><svg class="section-icon"><use href="#icon-book"/></svg>Exercises<span class="section-count">{len(exercises)}</span></div>'

    if not exercises:
        html += '<div class="ex-empty">No exercises yet</div>'
        return html

    # Controls bar: search + sort + clear
    html += f'<div class="controls-bar" data-course="{slug}">'
    html += '<div class="search-wrap">'
    html += '<svg class="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.5" y2="16.5"/></svg>'
    html += f'<input type="search" class="search-input" placeholder="Search title, topic, method, source..." oninput="applyFilters(\'{slug}\')" id="search-{slug}"/>'
    html += '</div>'
    html += f'<select class="sort-select" id="sort-{slug}" onchange="applyFilters(\'{slug}\')">'
    html += '<option value="default">Sort: default</option>'
    html += '<option value="week-asc">Week ↑</option>'
    html += '<option value="week-desc">Week ↓</option>'
    html += '<option value="title">Title A→Z</option>'
    html += '<option value="topic">Topic A→Z</option>'
    html += '<option value="type">Type</option>'
    html += '</select>'
    html += f'<button class="clear-btn" onclick="clearFilters(\'{slug}\')">Clear</button>'
    html += '</div>'

    # Multi-select filter groups
    html += f'<div class="filter-groups" data-filter-course="{slug}">'

    def _group(label: str, group_key: str, items: list, label_fn=None):
        out = '<div class="filter-group">'
        out += f'<span class="filter-group-label">{label}</span>'
        out += '<div class="filter-pills">'
        for v in items:
            disp = label_fn(v) if label_fn else str(v)
            out += f'<button class="filter-pill" data-filter-course="{slug}" data-filter-group="{group_key}" data-filter-value="{v}" onclick="toggleFilter(this)">{disp}</button>'
        out += '</div></div>'
        return out

    html += _group("Week", "week", weeks, lambda v: f"W{v}")
    html += _group("Topic", "topic", topics)
    html += _group("Type", "type", types, lambda v: TYPE_LABELS.get(v, v.capitalize()))

    html += '</div>'

    # Match count + empty state
    html += f'<div class="match-count" id="match-count-{slug}"></div>'

    # Cards
    html += f'<div class="exercise-list" data-exercise-course="{slug}">'
    for i, ex in enumerate(exercises):
        meta = ex["meta"]
        ex_id = meta.get("id", f"{slug}-ex-{i}")
        eid = f'{slug}-ex-{i}'
        week = meta.get("week", "")
        topic = meta.get("topic", "")
        ex_type = meta.get("type", "recommended")
        methods = meta.get("methods", [])
        title = meta.get("title", meta.get("id", "Exercise"))
        source = meta.get("source", "")
        verified = meta.get("verified_against_answer_key")
        viewer = ex.get("viewer")

        # Build searchable blob (all lowercase)
        blob_parts = [title, topic, source, ex_type, str(week)] + list(methods)
        searchblob = " ".join(str(p) for p in blob_parts if p).lower().replace('"', "&quot;")

        html += (
            f'<div class="exercise-card" id="card-{eid}" '
            f'data-ex-id="{ex_id}" '
            f'data-ex-week="{week}" '
            f'data-ex-topic="{topic}" '
            f'data-ex-type="{ex_type}" '
            f'data-search="{searchblob}">'
        )
        html += f'<div class="ex-header" onclick="toggleExercise(\'{eid}\')">'
        html += '<div class="ex-header-main">'
        html += f'<div class="ex-title">{title}</div>'
        html += '<div class="ex-tags">'
        if week:
            html += f'<span class="ex-tag ex-tag-week">W{week}</span>'
        type_label = TYPE_LABELS.get(ex_type, ex_type.capitalize())
        html += f'<span class="ex-tag ex-tag-type type-{ex_type}">{type_label}</span>'
        if topic:
            html += f'<span class="ex-tag ex-tag-topic">{topic}</span>'
        for m in methods:
            html += f'<span class="ex-tag ex-tag-method">{m}</span>'
        if verified is True:
            html += '<span class="ex-tag ex-tag-verified" title="Verified against answer key">✓ verified</span>'
        elif isinstance(verified, str):
            html += f'<span class="ex-tag ex-tag-partial" title="{_escape_html(verified)}">⚠ partial</span>'
        html += '</div></div>'
        html += '<div class="ex-header-actions">'
        if viewer:
            v_id = f"ex-{ex_id}"
            html += (
                f'<a class="ex-inline-btn primary" href="#" '
                f'data-viewer-id="{v_id}" '
                f'onclick="event.stopPropagation(); return openViewer(event, this)" '
                f'title="Open full illustrated solution">View full</a>'
            )
        html += f'<svg class="ex-toggle" id="toggle-{eid}"><use href="#icon-chevron"/></svg>'
        html += '</div>'
        html += '</div>'

        # Body
        html += f'<div class="ex-body" id="body-{eid}">'
        html += '<div class="ex-body-inner">'
        if source:
            html += f'<div class="ex-source-line">Source: {source}</div>'
        for section_name, section_content in ex["sections"].items():
            html += f'<h4>{section_name}</h4>'
            html += f'<div class="section-md" data-md>{_escape_html(section_content)}</div>'
        html += '</div></div>'
        html += '</div>'

    html += '</div>'

    # Emit inline viewer templates (script type="text/html") for all exercises with viewers
    for i, ex in enumerate(exercises):
        meta = ex["meta"]
        ex_id = meta.get("id", f"{slug}-ex-{i}")
        viewer_content = ex.get("viewer_content")
        if not viewer_content:
            continue
        v_id = f"ex-{ex_id}"
        escaped = viewer_content.replace("</script>", "__ENDSCRIPT__")
        html += f'<script type="text/html" id="viewer-src-{v_id}">{escaped}</script>'

    return html


def render_progress(course: dict, exercises: list[dict]) -> str:
    """Thin progress bars per week."""
    if not exercises:
        return ""

    slug = course.get("slug", "")
    topics = course.get("topics", [])

    # Count exercises per week
    week_counts = {}
    for ex in exercises:
        w = ex["meta"].get("week")
        if w:
            week_counts[w] = week_counts.get(w, 0) + 1

    if not week_counts:
        return ""

    max_count = max(week_counts.values()) if week_counts else 1

    html = f'<div class="section-header"><svg class="section-icon"><use href="#icon-chart"/></svg>Progress<span class="section-count">{len(exercises)} total</span></div>'
    html += '<div class="progress-section">'

    for t in topics:
        w = t.get("week")
        if t.get("holiday"):
            continue
        count = week_counts.get(w, 0)
        pct = (count / max_count * 100) if max_count > 0 else 0

        html += '<div class="progress-row">'
        html += f'<span class="progress-label">Week {w}: {count} exercise{"s" if count != 1 else ""}</span>'
        html += f'<div class="progress-track"><div class="progress-fill" style="width:{pct}%"></div></div>'
        html += f'<span class="progress-count">{count}</span>'
        html += '</div>'

    html += '</div>'
    return html


# ---------------------------------------------------------------------------
# Proof viewers: render session-prep/proofs-guide.md sections as standalone
# HTML pages in output/ so the proof-tracker can link to them.
# ---------------------------------------------------------------------------

PROOF_VIEWER_TEMPLATE = """<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<title>__TITLE__</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<style>
:root {
  --bg:#fafaf7; --text:#1a1a1a; --muted:#666;
  --accent:#2c5f2d; --rule:#ddd; --code-bg:#f0efe9;
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: 'Charter','Iowan Old Style','Georgia',serif;
  background: var(--bg); color: var(--text);
  max-width: 760px; margin: 0 auto; padding: 28px 32px 80px;
  line-height: 1.55; font-size: 16px;
}
article > h1:first-child {
  font-family: -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
  font-size: 1.7rem; margin: 0 0 4px; color: var(--accent);
}
h2, h3, h4, h5 {
  font-family: -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
  margin-top: 1.6em;
}
h3 {
  font-size: 1.1rem; color: var(--accent);
  border-bottom: 1px solid var(--rule); padding-bottom: 4px;
}
h4 { font-size: 1rem; }
hr { border: none; border-top: 1px solid var(--rule); margin: 1.6em 0; }
pre {
  background: var(--code-bg); padding: 12px 14px; border-radius: 4px;
  overflow-x: auto; font-size: 0.85rem; line-height: 1.4;
  font-family: 'JetBrains Mono','Menlo','Consolas',monospace;
}
code { font-family: 'JetBrains Mono','Menlo','Consolas',monospace; font-size: 0.9em; }
pre code { background: transparent; padding: 0; }
:not(pre) > code {
  background: var(--code-bg); padding: 1px 5px; border-radius: 3px;
}
table { border-collapse: collapse; margin: 1em 0; font-size: 0.95em; }
th, td { border: 1px solid var(--rule); padding: 6px 10px; }
th { background: var(--code-bg); }
blockquote {
  border-left: 3px solid var(--accent); padding-left: 14px;
  color: var(--muted); margin: 1em 0; font-style: italic;
}
.math-block { margin: 1em 0; text-align: center; overflow-x: auto; }
strong { font-weight: 600; }
a { color: var(--accent); }
</style>
</head>
<body>
<article id="content"></article>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<script>
const MD = __MD_JSON__;
function renderMd(md) {
  const blocks = [];
  md = md.replace(/\\$\\$([\\s\\S]*?)\\$\\$/g, (_, m) => {
    blocks.push({type:'block', tex: m});
    return '@@MATHBLOCK' + (blocks.length-1) + '@@';
  });
  md = md.replace(/\\$([^\\n$]+?)\\$/g, (_, m) => {
    blocks.push({type:'inline', tex: m});
    return '@@MATHINLINE' + (blocks.length-1) + '@@';
  });
  let html = marked.parse(md);
  html = html.replace(/@@MATHBLOCK(\\d+)@@/g, (_, i) => {
    return '<div class="math-block">$$' + blocks[+i].tex + '$$</div>';
  });
  html = html.replace(/@@MATHINLINE(\\d+)@@/g, (_, i) => {
    return '$' + blocks[+i].tex + '$';
  });
  return html;
}
document.getElementById('content').innerHTML = renderMd(MD);
renderMathInElement(document.body, {
  delimiters: [
    {left:'$$', right:'$$', display:true},
    {left:'$', right:'$', display:false}
  ],
  throwOnError: false
});
</script>
</body>
</html>
"""


def _render_proof_viewer_html(title: str, md: str) -> str:
    return (
        PROOF_VIEWER_TEMPLATE
        .replace("__TITLE__", _escape_html(title))
        .replace("__MD_JSON__", json.dumps(md, ensure_ascii=False))
    )


def generate_proof_viewers(course: dict) -> int:
    """Split <course>/session-prep/proofs-guide.md into one HTML viewer per
    proof, written to output/<viewer> as configured in proof-tracker. Each
    page is self-contained (KaTeX + marked.js from CDN) so it works inside
    the panel's iframe srcdoc."""
    slug = course.get("slug", "")
    widget_data = course.get("widget_data", {}) or {}
    pt = widget_data.get("proof-tracker", {}) or {}
    proofs = pt.get("proofs", []) or []
    if not proofs:
        return 0

    guide_path = COURSES_DIR / slug / "session-prep" / "proofs-guide.md"
    if not guide_path.exists():
        return 0

    text = guide_path.read_text(encoding="utf-8")
    section_re = re.compile(r"^## (\d+)\.\s*(.+)$", re.MULTILINE)
    matches = list(section_re.finditer(text))
    if not matches:
        return 0

    sections: dict[int, tuple[str, str]] = {}
    for i, m in enumerate(matches):
        num = int(m.group(1))
        title = m.group(2).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body_full = text[start:end]
        # Stop at any subsequent non-numbered ## section (e.g. "## Snabbreferens")
        body = re.split(r"^## (?!\d+\.)", body_full, flags=re.MULTILINE)[0]
        # Trim leading separator/whitespace
        body = re.sub(r"^\s*---\s*\n", "", body).strip()
        sections[num] = (title, body)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    written = 0
    for i, p in enumerate(proofs, start=1):
        viewer_name = (p.get("viewer") or "").strip()
        if not viewer_name:
            continue
        sec = sections.get(i)
        if not sec:
            continue
        section_title, body = sec
        display = p.get("name") or section_title
        full_md = f"# {display}\n\n{body}"
        html = _render_proof_viewer_html(display, full_md)
        viewer_path = OUTPUT_DIR / viewer_name
        viewer_path.parent.mkdir(parents=True, exist_ok=True)
        viewer_path.write_text(html, encoding="utf-8")
        written += 1
    return written


def render_proof_tracker(course: dict) -> str:
    """3-stage checkbox list, only if proof-tracker in widgets."""
    widgets = course.get("widgets", [])
    if "proof-tracker" not in widgets:
        return ""

    slug = course.get("slug", "")
    widget_data = course.get("widget_data", {})
    pt_data = widget_data.get("proof-tracker", {})
    proofs = pt_data.get("proofs", [])

    if not proofs:
        return ""

    html = '<div class="section-header"><svg class="section-icon"><use href="#icon-shield"/></svg>Proof Tracker<span class="section-count">click the circle to cycle status, click the name to open</span></div>'
    html += f'<div class="proof-list" data-proof-slug="{slug}">'

    for i, proof in enumerate(proofs):
        name = proof.get("name", "")
        ref = proof.get("ref", "")
        status = proof.get("status", "not-started")
        priority = proof.get("priority", False)
        viewer = proof.get("viewer", "")
        viewer_content = None
        if viewer:
            viewer_path = (OUTPUT_DIR / viewer).resolve()
            if viewer_path.exists():
                try:
                    viewer_content = viewer_path.read_text(encoding="utf-8")
                except Exception:
                    viewer_content = None
            if not viewer_content:
                viewer = ""

        html += f'<div class="proof-item" data-proof-index="{i}" data-proof-default="{status}">'
        # Status circle: click to cycle
        html += f'<button class="proof-status" id="proof-{slug}-{i}" onclick="event.stopPropagation(); cycleProof(\'{slug}\', {i})" title="Click to cycle: not started / practicing / mastered"></button>'
        # Name: click to open viewer if available
        if viewer and viewer_content:
            v_id = f"proof-{slug}-{i}"
            html += (
                f'<a class="proof-name proof-link" href="#" '
                f'data-viewer-id="{v_id}" '
                f'onclick="return openViewer(event, this)" '
                f'title="Open full proof with visualizations">{name}</a>'
            )
            # Inline script template
            escaped = viewer_content.replace("</script>", "__ENDSCRIPT__")
            html += f'<script type="text/html" id="viewer-src-{v_id}">{escaped}</script>'
        else:
            html += f'<span class="proof-name proof-no-link" title="No viewer page yet">{name}</span>'
        if ref:
            html += f'<span class="proof-ref">{ref}</span>'
        if priority:
            html += '<span class="proof-priority" title="Priority proof"><svg><use href="#icon-star"/></svg></span>'
        if viewer:
            html += '<span class="proof-viewer-badge" title="Viewer available">View</span>'
        else:
            html += '<span class="proof-viewer-badge muted" title="Viewer not written yet">—</span>'
        html += '</div>'

    html += '</div>'
    return html


def _safe_filename(name: str) -> str:
    """Lowercase, ASCII, no spaces. Keeps extension."""
    base = re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-")
    return base.lower() or "file"


def _stage_file(slug: str, src_relpath: str, subdir: str, dest_name: str | None = None) -> str | None:
    """Copy courses/{slug}/materials/{src_relpath} -> output/{subdir}/{slug}/{dest_name}.
    Returns URL path (relative to panel.html) or None if source missing.
    mtime-checked so re-builds are cheap."""
    src = COURSES_DIR / slug / "materials" / src_relpath
    if not src.exists():
        return None
    final_name = dest_name or _safe_filename(Path(src_relpath).name)
    dest_dir = OUTPUT_DIR / subdir / slug
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / final_name
    if not dest.exists() or src.stat().st_mtime > dest.stat().st_mtime:
        shutil.copy2(src, dest)
    return f"{subdir}/{quote(slug)}/{quote(final_name)}"


def _stage_book_pdf(slug: str, src_filename: str) -> str | None:
    """Course book PDF -> output/books/{slug}/book.pdf. Stable name for iframe src."""
    return _stage_file(slug, src_filename, "books", dest_name="book.pdf")


def render_materials_shelf(course: dict) -> str:
    """Grid of cards linking to course materials (PDFs)."""
    widgets = course.get("widgets", [])
    if "materials-shelf" not in widgets:
        return ""

    slug = course.get("slug", "")
    widget_data = course.get("widget_data", {}) or {}
    items = widget_data.get("materials-shelf", []) or []
    if not items:
        return ""

    html = '<div class="section-header"><svg class="section-icon"><use href="#icon-file"/></svg>Materials<span class="section-count">course PM, assignments, notes, slides</span></div>'
    html += '<div class="materials-grid">'

    for it in items:
        if not isinstance(it, dict):
            continue
        src_relpath = it.get("file", "")
        title = it.get("title", src_relpath or "Untitled")
        note = it.get("note", "")
        category = it.get("category", "general")
        url_path = _stage_file(slug, src_relpath, "materials") if src_relpath else None

        cls = f'material-card cat-{category}'
        if url_path:
            html += f'<a class="{cls}" href="{url_path}" target="_blank" rel="noopener">'
        else:
            html += f'<div class="{cls}" title="File missing">'
        html += '<div class="material-card-icon"><svg><use href="#icon-file"/></svg></div>'
        html += '<div class="material-card-body">'
        html += f'<div class="material-card-title">{title}</div>'
        if note:
            html += f'<div class="material-card-note">{note}</div>'
        if not url_path and src_relpath:
            html += f'<div class="material-card-missing">missing: {src_relpath}</div>'
        html += '</div>'
        html += '</a>' if url_path else '</div>'

    html += '</div>'
    return html


_OLD_EXAM_RE = re.compile(r"^(\d{6})PDE(solutions)?\.pdf$", re.IGNORECASE)


def _parse_old_exam_filename(name: str) -> tuple[str, bool] | None:
    """Returns (iso_date, is_solution) or None if name doesn't match the pattern."""
    m = _OLD_EXAM_RE.match(name)
    if not m:
        return None
    yymmdd = m.group(1)
    yy, mm, dd = yymmdd[0:2], yymmdd[2:4], yymmdd[4:6]
    # 2-digit year heuristic: 00-79 -> 2000s, 80-99 -> 1900s
    century = "20" if int(yy) < 80 else "19"
    iso = f"{century}{yy}-{mm}-{dd}"
    return iso, bool(m.group(2))


def render_old_exams(course: dict) -> str:
    """List of old exam pairs (problems + solutions) auto-discovered from materials/Old exams/."""
    widgets = course.get("widgets", [])
    if "old-exams" not in widgets:
        return ""

    slug = course.get("slug", "")
    exam_dir = COURSES_DIR / slug / "materials" / "Old exams"
    if not exam_dir.exists():
        return ""

    pairs: dict[str, dict] = {}
    for f in sorted(exam_dir.glob("*.pdf")):
        parsed = _parse_old_exam_filename(f.name)
        if not parsed:
            continue
        iso, is_sol = parsed
        pairs.setdefault(iso, {})
        url = _stage_file(slug, f"Old exams/{f.name}", "exams")
        pairs[iso]["solutions" if is_sol else "problems"] = url

    if not pairs:
        return ""

    html = '<div class="section-header"><svg class="section-icon"><use href="#icon-exam"/></svg>Old exams<span class="section-count">click circle to mark progress</span></div>'
    html += f'<div class="old-exams-table" data-old-exam-slug="{slug}">'

    # Sort newest first
    for iso in sorted(pairs.keys(), reverse=True):
        p = pairs[iso]
        problems_url = p.get("problems")
        solutions_url = p.get("solutions")
        # Pretty date
        try:
            pretty = datetime.strptime(iso, "%Y-%m-%d").strftime("%d %b %Y")
        except ValueError:
            pretty = iso
        html += f'<div class="old-exam-row" data-exam-iso="{iso}">'
        html += f'<button class="old-exam-status" onclick="cycleOldExam(\'{slug}\', \'{iso}\')" title="Click to cycle: not started / attempted / done"></button>'
        html += '<div>'
        html += f'<div class="old-exam-date">{pretty}</div>'
        html += f'<div class="old-exam-meta">{iso}</div>'
        html += '</div>'
        if problems_url:
            html += f'<a class="old-exam-link problems" href="{problems_url}" target="_blank" rel="noopener">Exam</a>'
        else:
            html += '<span class="old-exam-link muted">Exam</span>'
        if solutions_url:
            html += f'<a class="old-exam-link solutions" href="{solutions_url}" target="_blank" rel="noopener">Solutions</a>'
        else:
            html += '<span class="old-exam-link muted">Solutions</span>'
        html += '</div>'

    html += '</div>'
    return html


def render_study_plan(course: dict) -> str:
    """Trackable list of study items with exam-relevance scoring and a 'recommended next' pick.
    Reads widget_data['study-plan']['items'] (list of dicts)."""
    widgets = course.get("widgets", [])
    if "study-plan" not in widgets:
        return ""

    slug = course.get("slug", "")
    widget_data = course.get("widget_data", {}) or {}
    sp = widget_data.get("study-plan", {}) or {}
    items = sp.get("items", []) or []
    exam_total = sp.get("exam_total", 0)
    if not items:
        return ""

    # Pre-compute max relevance for normalization (in case exam_total wasn't set)
    max_count = exam_total or max((it.get("exam_count", 0) for it in items), default=1)
    max_count = max(max_count, 1)

    # Recommended next: highest exam_count among items with default not-understood status.
    # JS will refine using localStorage at runtime; we render a static initial pick from defaults.
    candidates = [it for it in items if (it.get("status") or "not-started") != "understood"]
    candidates.sort(key=lambda x: -x.get("exam_count", 0))
    recommended = candidates[0] if candidates else None

    html = '<div class="section-header"><svg class="section-icon"><use href="#icon-shield"/></svg>Study plan<span class="section-count">click circle to cycle: not started / studying / understood</span></div>'
    html += '<div class="study-plan">'

    # Summary
    n_total = len(items)
    n_understood_default = sum(1 for it in items if (it.get("status") or "not-started") == "understood")
    html += f'<div class="study-plan-summary" data-study-summary-slug="{slug}">'
    html += f'<strong><span data-study-understood>{n_understood_default}</span></strong> of <strong>{n_total}</strong> items understood. Recommended next is highlighted below.'
    html += '</div>'

    # Recommended card
    if recommended:
        rid = recommended.get("id", "")
        rtitle = recommended.get("title", rid)
        rcount = recommended.get("exam_count", 0)
        rref = recommended.get("ref", "")
        meta = []
        if rref:
            meta.append(rref)
        meta.append(f"{rcount}/{max_count} exams")
        html += f'<div class="study-plan-recommended" data-study-recommended-slug="{slug}" data-study-recommended-id="{rid}">'
        html += '<div class="study-plan-recommended-body">'
        html += '<div class="study-plan-recommended-label">Recommended next</div>'
        html += f'<div class="study-plan-recommended-title" data-study-rec-title>{rtitle}</div>'
        html += f'<div class="study-plan-recommended-meta" data-study-rec-meta>{" · ".join(meta)}</div>'
        html += '</div>'
        html += '</div>'

    # Items list
    html += f'<div class="study-plan-list" data-study-slug="{slug}" data-study-max="{max_count}">'
    for it in items:
        sid = it.get("id", "")
        title = it.get("title", sid)
        type_ = it.get("type", "concept")
        status = it.get("status", "not-started")
        ref = it.get("ref", "")
        slides = it.get("slides", []) or []
        count = it.get("exam_count", 0)
        appearances = it.get("appearances", []) or []
        note = it.get("note", "")

        pct = int(round(100 * count / max_count)) if max_count else 0
        html += f'<div class="study-item" data-study-id="{sid}" data-study-default="{status}" data-study-count="{count}">'
        html += f'<button class="study-item-status" onclick="event.stopPropagation(); cycleStudyItem(\'{slug}\', \'{sid}\')" title="Click to cycle"></button>'
        html += '<div class="study-item-main" onclick="toggleStudyItem(this.parentElement)">'
        html += f'<div class="study-item-title">{title}</div>'
        meta_parts = [f'<span class="study-item-tag t-{type_}">{type_}</span>']
        if ref:
            meta_parts.append(f'<span>{ref}</span>')
        if slides:
            slide_links = []
            for s in slides:
                url = _stage_file(slug, s, "slides")
                label = Path(s).stem
                if url:
                    slide_links.append(f'<a href="{url}" target="_blank" rel="noopener" onclick="event.stopPropagation()" style="color:var(--primary)">{label}</a>')
                else:
                    slide_links.append(f'<span title="missing">{label}</span>')
            meta_parts.append("Slides: " + " ".join(slide_links))
        html += f'<div class="study-item-meta">{"".join(meta_parts)}</div>'
        html += '</div>'
        html += '<div class="study-item-relevance" onclick="toggleStudyItem(this.parentElement)">'
        html += f'<div class="study-item-relevance-label">{count}/{max_count}</div>'
        html += f'<div class="study-item-relevance-bar"><div class="study-item-relevance-fill" style="width:{pct}%"></div></div>'
        html += '</div>'
        html += '<svg class="study-item-chevron" onclick="toggleStudyItem(this.parentElement)"><use href="#icon-chevron"/></svg>'
        # Details (always rendered, hidden by CSS)
        html += '<div class="study-item-details">'
        if note:
            html += f'<strong>Note:</strong> {note}<br>'
        if appearances:
            html += '<strong>Appeared in:</strong>'
            html += '<div class="study-item-appearances">'
            for a in sorted(appearances, reverse=True):
                html += f'<span class="study-item-appearance">{a}</span>'
            html += '</div>'
        html += '</div>'
        html += '</div>'
    html += '</div>'

    html += '</div>'
    return html


def render_book_reader(course: dict) -> str:
    """Inline PDF viewer for the course book. Only renders if 'book-reader' in widgets."""
    widgets = course.get("widgets", [])
    if "book-reader" not in widgets:
        return ""

    slug = course.get("slug", "")
    widget_data = course.get("widget_data", {}) or {}
    book = widget_data.get("book-reader", {}) or {}

    src_filename = book.get("file")
    if not src_filename:
        return ""

    title = book.get("title", "Course book")
    author = book.get("author", "")
    edition = book.get("edition", "")
    start_page = book.get("page", 1)
    height = book.get("height", 900)
    open_default = bool(book.get("open", True))

    url_path = _stage_book_pdf(slug, src_filename)

    html = '<div class="section-header"><svg class="section-icon"><use href="#icon-book"/></svg>Course book<span class="section-count">read inline or pop out</span></div>'

    if not url_path:
        html += (
            '<div class="book-reader"><div class="book-reader-missing">'
            f'PDF not found at <code>courses/{slug}/materials/{src_filename}</code>.'
            '</div></div>'
        )
        return html

    pdf_src = f"{url_path}#page={start_page}&view=FitH&toolbar=1"
    meta_parts = [p for p in (author, edition) if p]
    meta_html = f'<div class="book-reader-meta">{" · ".join(meta_parts)}</div>' if meta_parts else ""
    open_attr = " open" if open_default else ""

    html += f'<details class="book-reader"{open_attr}>'
    html += '<summary>'
    html += f'<div><div class="book-reader-title">{title}</div>{meta_html}</div>'
    html += '<div class="book-reader-actions">'
    html += f'<a class="book-reader-link" href="{url_path}" target="_blank" rel="noopener" onclick="event.stopPropagation()">Pop out</a>'
    html += '<svg class="book-reader-chevron"><use href="#icon-chevron"/></svg>'
    html += '</div>'
    html += '</summary>'
    html += f'<div class="book-reader-frame-wrap" style="height:{int(height)}px">'
    html += f'<iframe class="book-reader-frame" src="{pdf_src}" title="{title}" loading="lazy"></iframe>'
    html += '</div>'
    html += '</details>'
    return html


def render_course_page(course: dict, exercises: list[dict]) -> str:
    """Assemble all widgets for one course."""
    slug = course.get("slug", "")
    name = course.get("name", slug)
    code = course.get("code", "")
    role = course.get("role", "student")

    role_cls = f"course-role-{role}"

    html = f'<div class="course-page" id="page-{slug}">'
    html += '<div class="course-header-block">'
    html += f'<div class="course-name">{name}<span class="course-role {role_cls}">{role}</span></div>'
    html += f'<div class="course-code">{code}</div>'
    html += '</div>'

    html += render_countdowns(course)
    html += render_materials_shelf(course)
    html += render_week_cards(course, exercises)
    html += render_progress(course, exercises)
    html += render_study_plan(course)
    html += render_proof_tracker(course)
    html += render_old_exams(course)
    html += render_exercise_library(course, exercises)
    html += render_book_reader(course)

    html += '</div>'
    return html


def render_overview(courses_with_exercises: list[tuple[dict, list[dict]]]) -> str:
    """Summary cards per course."""
    html = '<div class="course-page" id="page-overview">'
    html += '<div class="course-header-block">'
    html += '<div class="course-name">Overview</div>'
    html += '<div class="course-code">All courses</div>'
    html += '</div>'
    html += '<div class="overview-grid">'

    for config, exercises in courses_with_exercises:
        slug = config.get("slug", "")
        name = config.get("name", slug)
        code = config.get("code", "")
        exam = config.get("exam", {})
        exam_date = exam.get("date", "") if isinstance(exam, dict) else ""
        count = len(exercises)
        topics_set = set(ex["meta"].get("topic", "") for ex in exercises if ex["meta"].get("topic"))

        html += f'<div class="overview-card" onclick="switchTo(\'{slug}\')">'
        html += f'<div class="overview-stat">{count}</div>'
        html += '<div class="overview-info">'
        html += f'<div class="overview-name">{name}</div>'
        meta_parts = []
        if code:
            meta_parts.append(code)
        if topics_set:
            meta_parts.append(f"{len(topics_set)} topics")
        if exam_date:
            meta_parts.append(f"Exam {exam_date}")
        html += f'<div class="overview-meta">{" / ".join(meta_parts)}</div>'
        html += '</div></div>'

    html += '</div></div>'
    return html


# ---------------------------------------------------------------------------
# JS Runtime
# ---------------------------------------------------------------------------

def render_js(data_json: str) -> str:
    return """
const DATA = """ + data_json + """;

// ---- State ----
let activePage = 'overview';

// ---- Init ----
function init() {
  highlightWeeks();
  computeCountdowns();
  setInterval(computeCountdowns, 60000);
  loadProofStates();
  loadOldExamStates();
  loadStudyItemStates();
  renderMarkdown();
  switchTo('overview');
}

// ---- Navigation ----
function switchTo(slug) {
  activePage = slug;
  document.querySelectorAll('.course-page').forEach(p => p.classList.remove('active'));
  const page = document.getElementById('page-' + slug);
  if (page) page.classList.add('active');

  document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
  const btn = document.querySelector('[data-nav="' + slug + '"]');
  if (btn) btn.classList.add('active');
}

// ---- Countdowns ----
function computeCountdowns() {
  document.querySelectorAll('.countdown-row').forEach(row => {
    const slug = row.dataset.slug;
    const examDate = row.dataset.examDate;
    const periodStart = row.dataset.periodStart;
    const periodEnd = row.dataset.periodEnd;
    let schedule;
    try { schedule = JSON.parse(row.dataset.schedule); } catch(e) { schedule = []; }

    // Exam countdown
    if (examDate) {
      const examEl = document.getElementById('cd-exam-' + slug);
      if (examEl) {
        const now = new Date();
        const exam = new Date(examDate + 'T00:00:00');
        const diff = Math.ceil((exam - now) / (1000 * 60 * 60 * 24));
        const numEl = examEl.querySelector('.cd-exam-num');
        if (numEl) {
          if (diff < 0) {
            numEl.textContent = 'Done';
            numEl.parentElement.querySelector('.countdown-unit').textContent = '';
          } else {
            numEl.textContent = diff;
          }
          // Color shift
          const valueEl = numEl.parentElement;
          if (diff > 30) valueEl.style.color = 'var(--text-dim)';
          else if (diff > 14) valueEl.style.color = 'var(--secondary)';
          else valueEl.style.color = 'var(--danger)';
        }
      }
    }

    // Next session
    if (schedule.length > 0 && periodStart && periodEnd) {
      const nextEl = document.getElementById('cd-next-' + slug);
      if (nextEl) {
        const next = findNextSession(schedule, periodStart, periodEnd);
        const dayEl = nextEl.querySelector('.cd-next-day');
        const detailEl = nextEl.querySelector('.cd-next-detail');
        if (next) {
          const now = new Date();
          const diff = Math.ceil((next.date - now) / (1000 * 60 * 60 * 24));
          if (diff === 0) dayEl.textContent = 'Today';
          else if (diff === 1) dayEl.textContent = 'Tomorrow';
          else { dayEl.innerHTML = diff + '<span class="countdown-unit">days</span>'; }
          detailEl.textContent = next.day + ' ' + next.time + ' (' + next.type + ')';
        } else {
          dayEl.textContent = '--';
          detailEl.textContent = 'No upcoming sessions';
        }
      }
    }
  });
}

function findNextSession(schedule, periodStart, periodEnd) {
  const dayMap = { 'Mon': 1, 'Tue': 2, 'Wed': 3, 'Thu': 4, 'Fri': 5, 'Sat': 6, 'Sun': 0 };
  const pStart = new Date(periodStart + 'T00:00:00');
  const pEnd = new Date(periodEnd + 'T23:59:59');
  const now = new Date();

  let best = null;
  for (let dayOffset = 0; dayOffset < 14; dayOffset++) {
    const check = new Date(now);
    check.setDate(check.getDate() + dayOffset);
    check.setHours(0, 0, 0, 0);

    if (check < pStart || check > pEnd) continue;

    const dow = check.getDay();
    for (const s of schedule) {
      const target = dayMap[s.day];
      if (target === undefined || target !== dow) continue;

      const timeParts = s.time.split('-')[0].split(':');
      const sessionDate = new Date(check);
      sessionDate.setHours(parseInt(timeParts[0]), parseInt(timeParts[1] || 0), 0, 0);

      if (sessionDate > now) {
        if (!best || sessionDate < best.date) {
          best = { date: sessionDate, day: s.day, time: s.time, type: s.type || 'session' };
        }
      }
    }
    if (best && dayOffset > 0) break; // Found one in the future, no need to look further
  }
  return best;
}

// ---- Week highlighting ----
function highlightWeeks() {
  const now = new Date();
  // ISO week number
  const d = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()));
  const dayNum = d.getUTCDay() || 7;
  d.setUTCDate(d.getUTCDate() + 4 - dayNum);
  const yearStart = new Date(Date.UTC(d.getUTCFullYear(), 0, 1));
  const currentWeek = Math.ceil((((d - yearStart) / 86400000) + 1) / 7);

  document.querySelectorAll('.week-card').forEach(card => {
    const w = parseInt(card.dataset.week);
    if (w === currentWeek) card.classList.add('week-current');
    else if (w < currentWeek) card.classList.add('week-past');
  });
}

// ---- Exercise filtering (multi-select + search + sort) ----
function toggleFilter(btn) {
  btn.classList.toggle('active');
  applyFilters(btn.dataset.filterCourse);
}

function clearFilters(course) {
  document.querySelectorAll('.filter-pill[data-filter-course="' + course + '"]').forEach(p => p.classList.remove('active'));
  const search = document.getElementById('search-' + course);
  if (search) search.value = '';
  const sortSel = document.getElementById('sort-' + course);
  if (sortSel) sortSel.value = 'default';
  applyFilters(course);
}

function applyFilters(course) {
  const list = document.querySelector('.exercise-list[data-exercise-course="' + course + '"]');
  if (!list) return;

  // Collect active filter values grouped by filter-group
  const groups = {};
  document.querySelectorAll('.filter-pill[data-filter-course="' + course + '"].active').forEach(p => {
    const g = p.dataset.filterGroup;
    if (!groups[g]) groups[g] = new Set();
    groups[g].add(p.dataset.filterValue);
  });

  const searchEl = document.getElementById('search-' + course);
  const q = (searchEl ? searchEl.value : '').trim().toLowerCase();

  const cards = Array.from(list.querySelectorAll('.exercise-card'));
  let visible = 0;

  cards.forEach(card => {
    let ok = true;
    // AND across groups, OR within a group
    for (const g of Object.keys(groups)) {
      const vals = groups[g];
      let cardVal;
      if (g === 'week') cardVal = card.dataset.exWeek;
      else if (g === 'topic') cardVal = card.dataset.exTopic;
      else if (g === 'type') cardVal = card.dataset.exType;
      else cardVal = '';
      if (!vals.has(String(cardVal))) { ok = false; break; }
    }
    if (ok && q) {
      const blob = card.dataset.search || '';
      if (blob.indexOf(q) === -1) ok = false;
    }
    card.style.display = ok ? '' : 'none';
    if (ok) visible++;
  });

  // Sort
  const sortSel = document.getElementById('sort-' + course);
  const mode = sortSel ? sortSel.value : 'default';
  if (mode !== 'default') {
    const cmp = (a, b) => {
      if (mode === 'week-asc') return (parseInt(a.dataset.exWeek) || 0) - (parseInt(b.dataset.exWeek) || 0);
      if (mode === 'week-desc') return (parseInt(b.dataset.exWeek) || 0) - (parseInt(a.dataset.exWeek) || 0);
      if (mode === 'title') {
        const ta = (a.querySelector('.ex-title') || {}).textContent || '';
        const tb = (b.querySelector('.ex-title') || {}).textContent || '';
        return ta.localeCompare(tb, 'sv');
      }
      if (mode === 'topic') return (a.dataset.exTopic || '').localeCompare(b.dataset.exTopic || '', 'sv');
      if (mode === 'type') return (a.dataset.exType || '').localeCompare(b.dataset.exType || '');
      return 0;
    };
    const sorted = cards.slice().sort(cmp);
    sorted.forEach(c => list.appendChild(c));
  }

  const countEl = document.getElementById('match-count-' + course);
  if (countEl) {
    countEl.textContent = visible === cards.length
      ? ''
      : (visible + ' of ' + cards.length + ' shown');
  }
}

// ---- Viewer open: inline modal with iframe srcdoc ----
// The entire viewer HTML is embedded as <script type="text/html"> in the page
// so it works inside Cowork's sandboxed iframe (no computer:// required).
function openViewer(e, a) {
  if (e && e.preventDefault) e.preventDefault();
  if (e && e.stopPropagation) e.stopPropagation();
  const id = a.getAttribute('data-viewer-id');
  if (!id) return false;
  const src = document.getElementById('viewer-src-' + id);
  if (!src) return false;
  const modal = document.getElementById('viewer-modal');
  const iframe = document.getElementById('viewer-iframe');
  if (!modal || !iframe) return false;
  // Restore the placeholder back to real closing script tags
  iframe.srcdoc = src.textContent.split('__ENDSCRIPT__').join('</' + 'script>');
  modal.classList.add('open');
  document.body.style.overflow = 'hidden';
  return false;
}

function closeViewer() {
  const modal = document.getElementById('viewer-modal');
  const iframe = document.getElementById('viewer-iframe');
  if (!modal) return;
  modal.classList.remove('open');
  if (iframe) iframe.srcdoc = '';
  document.body.style.overflow = '';
}

document.addEventListener('keydown', function(e) {
  if (e.key === 'Escape') {
    const modal = document.getElementById('viewer-modal');
    if (modal && modal.classList.contains('open')) closeViewer();
  }
});

// ---- Week card expand/collapse ----
function toggleWeek(wid) {
  const details = document.getElementById('week-details-' + wid);
  const toggle = document.getElementById('week-toggle-' + wid);
  if (!details) return;
  details.classList.toggle('open');
  if (toggle) toggle.classList.toggle('open');

  if (details.classList.contains('open')) {
    // Lazy render any math blobs inside
    details.querySelectorAll('[data-md]').forEach(el => {
      if (!el.dataset.rendered) {
        el.innerHTML = mdToHtml(el.textContent);
        el.dataset.rendered = '1';
        renderMathIn(el);
      }
    });
  }
}

// ---- Jump to exercise card in library ----
function jumpToExercise(course, exId) {
  // Find card by data-ex-id
  const list = document.querySelector('.exercise-list[data-exercise-course="' + course + '"]');
  if (!list) return;
  const card = list.querySelector('.exercise-card[data-ex-id="' + exId + '"]');
  if (!card) return;

  // Ensure visible (clear filters if hidden)
  if (card.style.display === 'none') {
    clearFilters(course);
  }

  // Open the card's body
  const bodyEl = card.querySelector('.ex-body');
  if (bodyEl && !bodyEl.classList.contains('open')) {
    const header = card.querySelector('.ex-header');
    if (header) header.click();
  }

  card.scrollIntoView({ behavior: 'smooth', block: 'center' });
  card.classList.add('highlight-jump');
  setTimeout(() => card.classList.remove('highlight-jump'), 1600);
}

// ---- Card expand/collapse ----
function toggleExercise(eid) {
  const body = document.getElementById('body-' + eid);
  const toggle = document.getElementById('toggle-' + eid);
  if (!body) return;

  const isOpen = body.classList.contains('open');
  body.classList.toggle('open');
  toggle.classList.toggle('open');

  if (!isOpen) {
    // Lazy render KaTeX
    body.querySelectorAll('[data-md]').forEach(el => {
      if (!el.dataset.rendered) {
        el.innerHTML = mdToHtml(el.textContent);
        el.dataset.rendered = '1';
        renderMathIn(el);
      }
    });
  }
}

// ---- Markdown renderer ----
function renderMarkdown() {
  // Only render visible sections (overview etc.), exercise bodies are lazy
}

function mdToHtml(md) {
  let html = md;
  // Code blocks
  html = html.replace(/```([\\s\\S]*?)```/g, function(_, code) {
    return '<pre><code>' + escHtml(code.trim()) + '</code></pre>';
  });
  // Display math (before inline to avoid conflicts)
  html = html.replace(/\\$\\$([\\s\\S]*?)\\$\\$/g, function(_, eq) {
    return '<div class="math-block">$$' + eq + '$$</div>';
  });
  // Headers
  html = html.replace(/^### (.+)$/gm, '<h5>$1</h5>');
  // Bold
  html = html.replace(/\\*\\*(.+?)\\*\\*/g, '<strong>$1</strong>');
  // Lists
  html = html.replace(/^- (.+)$/gm, '<li>$1</li>');
  // Wrap consecutive li in ul
  html = html.replace(/((?:<li>.*?<\\/li>\\s*)+)/g, '<ul>$1</ul>');
  // Paragraphs
  html = html.replace(/\\n\\n+/g, '</p><p>');
  html = '<p>' + html + '</p>';
  // Clean up empty paragraphs
  html = html.replace(/<p>\\s*<\\/p>/g, '');
  html = html.replace(/<p>\\s*(<(?:div|ul|pre|h[1-6]))/g, '$1');
  html = html.replace(/(<\\/(?:div|ul|pre|h[1-6])>)\\s*<\\/p>/g, '$1');
  return html;
}

function escHtml(s) {
  return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}

// ---- KaTeX ----
function renderMathIn(el) {
  if (typeof renderMathInElement === 'function') {
    renderMathInElement(el, {
      delimiters: [
        { left: '$$', right: '$$', display: true },
        { left: '$', right: '$', display: false },
      ],
      throwOnError: false,
    });
  }
}

// ---- Proof tracker ----
function loadProofStates() {
  document.querySelectorAll('.proof-list').forEach(list => {
    const slug = list.dataset.proofSlug;
    const key = 'school_panel_' + slug + '_proofs';
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(key)) || {}; } catch(e) {}

    list.querySelectorAll('.proof-item').forEach(item => {
      const idx = item.dataset.proofIndex;
      const def = item.dataset.proofDefault;
      const status = saved[idx] || def || 'not-started';
      setProofVisual(slug, parseInt(idx), status);
    });
  });
}

function cycleProof(slug, idx) {
  const el = document.getElementById('proof-' + slug + '-' + idx);
  if (!el) return;

  const states = ['not-started', 'practicing', 'mastered'];
  let current = 'not-started';
  if (el.classList.contains('practicing')) current = 'practicing';
  else if (el.classList.contains('mastered')) current = 'mastered';

  const nextIdx = (states.indexOf(current) + 1) % states.length;
  const next = states[nextIdx];
  setProofVisual(slug, idx, next);

  // Save
  const key = 'school_panel_' + slug + '_proofs';
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(key)) || {}; } catch(e) {}
  saved[idx] = next;
  localStorage.setItem(key, JSON.stringify(saved));
}

function setProofVisual(slug, idx, status) {
  const el = document.getElementById('proof-' + slug + '-' + idx);
  if (!el) return;
  el.classList.remove('practicing', 'mastered');
  if (status === 'practicing') el.classList.add('practicing');
  else if (status === 'mastered') el.classList.add('mastered');
}

// ---- Study plan ----
function loadStudyItemStates() {
  document.querySelectorAll('.study-plan-list').forEach(list => {
    const slug = list.dataset.studySlug;
    const maxCount = parseInt(list.dataset.studyMax) || 1;
    const key = 'school_panel_' + slug + '_study';
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(key)) || {}; } catch(e) {}

    let understood = 0;
    list.querySelectorAll('.study-item').forEach(item => {
      const id = item.dataset.studyId;
      const def = item.dataset.studyDefault || 'not-started';
      const status = saved[id] || def;
      const btn = item.querySelector('.study-item-status');
      if (btn) btn.dataset.status = status;
      if (status === 'understood') understood++;
    });

    // Update summary count
    const summary = document.querySelector('.study-plan-summary[data-study-summary-slug="' + slug + '"] [data-study-understood]');
    if (summary) summary.textContent = understood;

    // Refresh recommendation: highest count among non-understood
    refreshStudyRecommendation(slug);
  });
}

function refreshStudyRecommendation(slug) {
  const list = document.querySelector('.study-plan-list[data-study-slug="' + slug + '"]');
  if (!list) return;
  const maxCount = parseInt(list.dataset.studyMax) || 1;
  let bestId = null, bestTitle = '', bestCount = -1, bestRef = '';
  list.querySelectorAll('.study-item').forEach(item => {
    const btn = item.querySelector('.study-item-status');
    const status = btn ? (btn.dataset.status || 'not-started') : 'not-started';
    if (status === 'understood') return;
    const c = parseInt(item.dataset.studyCount) || 0;
    if (c > bestCount) {
      bestCount = c;
      bestId = item.dataset.studyId;
      const title = item.querySelector('.study-item-title');
      bestTitle = title ? title.textContent : '';
    }
  });
  // Highlight in list
  list.querySelectorAll('.study-item').forEach(item => {
    item.classList.toggle('recommended', item.dataset.studyId === bestId);
  });
  // Update top card
  const card = document.querySelector('.study-plan-recommended[data-study-recommended-slug="' + slug + '"]');
  if (card) {
    if (bestId) {
      card.style.display = '';
      card.dataset.studyRecommendedId = bestId;
      const t = card.querySelector('[data-study-rec-title]');
      const m = card.querySelector('[data-study-rec-meta]');
      if (t) t.textContent = bestTitle;
      if (m) m.textContent = bestCount + '/' + maxCount + ' exams';
    } else {
      card.style.display = 'none';
    }
  }
}

function cycleStudyItem(slug, id) {
  const item = document.querySelector('.study-plan-list[data-study-slug="' + slug + '"] .study-item[data-study-id="' + id + '"]');
  if (!item) return;
  const btn = item.querySelector('.study-item-status');
  if (!btn) return;
  const states = ['not-started', 'studying', 'understood'];
  const current = btn.dataset.status || 'not-started';
  const next = states[(states.indexOf(current) + 1) % states.length];
  btn.dataset.status = next;
  const key = 'school_panel_' + slug + '_study';
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(key)) || {}; } catch(e) {}
  saved[id] = next;
  localStorage.setItem(key, JSON.stringify(saved));
  // Update count
  const list = document.querySelector('.study-plan-list[data-study-slug="' + slug + '"]');
  if (list) {
    const understood = list.querySelectorAll('.study-item-status[data-status="understood"]').length;
    const summary = document.querySelector('.study-plan-summary[data-study-summary-slug="' + slug + '"] [data-study-understood]');
    if (summary) summary.textContent = understood;
  }
  refreshStudyRecommendation(slug);
}

function toggleStudyItem(item) {
  if (!item || !item.classList) return;
  item.classList.toggle('expanded');
}

// ---- Old exam tracker ----
function loadOldExamStates() {
  document.querySelectorAll('.old-exams-table').forEach(table => {
    const slug = table.dataset.oldExamSlug;
    const key = 'school_panel_' + slug + '_old_exams';
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(key)) || {}; } catch(e) {}
    table.querySelectorAll('.old-exam-row').forEach(row => {
      const iso = row.dataset.examIso;
      const status = saved[iso] || 'not-started';
      const btn = row.querySelector('.old-exam-status');
      if (btn) btn.dataset.status = status;
    });
  });
}

function cycleOldExam(slug, iso) {
  const row = document.querySelector('.old-exams-table[data-old-exam-slug="' + slug + '"] .old-exam-row[data-exam-iso="' + iso + '"]');
  if (!row) return;
  const btn = row.querySelector('.old-exam-status');
  if (!btn) return;
  const states = ['not-started', 'attempted', 'done'];
  const current = btn.dataset.status || 'not-started';
  const next = states[(states.indexOf(current) + 1) % states.length];
  btn.dataset.status = next;
  const key = 'school_panel_' + slug + '_old_exams';
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(key)) || {}; } catch(e) {}
  saved[iso] = next;
  localStorage.setItem(key, JSON.stringify(saved));
}

document.addEventListener('DOMContentLoaded', init);
"""


# ---------------------------------------------------------------------------
# HTML Shell
# ---------------------------------------------------------------------------

def render_base(courses_with_exercises: list[tuple[dict, list[dict]]], course_pages_html: str, overview_html: str, css: str, js: str) -> str:
    """Outer HTML shell."""

    # Sidebar nav items
    nav_html = ""
    total_exercises = 0
    for config, exercises in courses_with_exercises:
        slug = config.get("slug", "")
        name = config.get("name", slug)
        count = len(exercises)
        total_exercises += count
        nav_html += f"""<button class="nav-btn" data-nav="{slug}" onclick="switchTo('{slug}')">
  <svg class="nav-icon"><use href="#icon-book"/></svg>
  {name}
  <span class="nav-count">{count}</span>
</button>"""

    generated = datetime.now().strftime("%Y-%m-%d %H:%M")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chalk</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<style>
{css}
</style>
</head>
<body>

{render_svg_symbols()}

<div class="app">
  <nav class="sidebar">
    <div class="sidebar-title">Courses</div>
    <button class="nav-btn active" data-nav="overview" onclick="switchTo('overview')">
      <svg class="nav-icon"><use href="#icon-overview"/></svg>
      Overview
      <span class="nav-count">{total_exercises}</span>
    </button>
    {nav_html}
    <div class="sidebar-footer">Updated {generated}</div>
  </nav>
  <main class="main">
    {overview_html}
    {course_pages_html}
  </main>
</div>

<!-- Inline viewer modal -->
<div class="viewer-modal" id="viewer-modal" onclick="if(event.target===this)closeViewer()">
  <div class="viewer-modal-dialog">
    <button class="viewer-modal-close" onclick="closeViewer()" title="Close (Esc)" aria-label="Close">&times;</button>
    <iframe id="viewer-iframe" srcdoc="" title="Viewer"></iframe>
  </div>
</div>

<script>
{js}
</script>
</body>
</html>"""


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _escape_html(s: str) -> str:
    """Minimal HTML escape for embedding raw markdown text in data-md divs."""
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Demo validation
# ---------------------------------------------------------------------------

def validate_viewers(config: dict, exercises: list[dict]) -> list[str]:
    """Warn if any exercise .md has no matching output/{id}.html viewer.

    Per the `school-exercises` skill, every finalized exercise must have an
    HTML viewer. This check catches the common mistake of saving the .md
    and skipping Step 3 of the skill.
    """
    warnings: list[str] = []
    for ex in exercises:
        ex_id = ex.get("id")
        if not ex_id:
            continue
        status = (ex.get("status") or "").lower()
        if status and status != "finalized":
            # Draft exercises don't need viewers yet
            continue
        viewer = OUTPUT_DIR / f"{ex_id}.html"
        if not viewer.exists():
            warnings.append(
                f"  {config.get('code', '?')}: exercise {ex_id} has no viewer "
                f"at output/{ex_id}.html — see school-exercises skill Step 3"
            )
    return warnings


def validate_demos(config: dict, exercises: list[dict]) -> list[str]:
    """Cross-check config demo list against exercise type: demo tags.

    Returns a list of warning strings. Empty means all good.
    Checks two directions:
      1. Config lists a demo ref but no exercise with that source has type: demo
      2. An exercise has type: demo but its source ref isn't in config demo list
    """
    warnings = []
    slug = config.get("slug", "?")
    weekly_plans = config.get("weekly_plans", {})

    # Group exercises by week
    by_week: dict[int, list[dict]] = {}
    for ex in exercises:
        w = ex["meta"].get("week")
        if w is not None:
            by_week.setdefault(int(w), []).append(ex)

    for week_num, plan in weekly_plans.items():
        week_num = int(week_num)
        demo_refs = plan.get("demo", [])
        week_exs = by_week.get(week_num, [])

        if not week_exs:
            continue  # No exercises materialized yet, skip

        def extract_ex_num(s: str) -> tuple[str, str]:
            """Extract (base_number, subparts) from a ref like 'Ö3.4 c-e' or 'övning 3.4 c, d, e'.
            Returns e.g. ('3.4', 'cde') or ('3.4', '') if no subparts."""
            s = re.sub(r"^[ÖöO]", "", s).strip()
            m = re.search(r"(\d+\.\d+)\s*(.*)", s)
            if not m:
                return (s.lower(), "")
            base = m.group(1)
            rest = re.sub(r"[^a-zA-Z]", "", m.group(2)).lower()
            return (base, rest)

        # Parse config demo refs
        config_demos_parsed = []
        for d in demo_refs:
            base, parts = extract_ex_num(d)
            config_demos_parsed.append((base, parts, d))

        # Check each exercise
        for ex in week_exs:
            source = ex["meta"].get("source", "")
            title = ex["meta"].get("title", "")
            ex_id = ex["meta"].get("id", ex.get("filename", "?"))
            is_demo = ex["meta"].get("type") == "demo"

            # Extract exercise number from source/title
            ex_base, ex_parts = "", ""
            for text in [title, source]:
                m = re.search(r"[ÖöO]?(\d+\.\d+)\s*(.*?)[\)\]\"]*$", text)
                if m:
                    ex_base = m.group(1)
                    ex_parts = re.sub(r"[^a-zA-Z]", "", m.group(2)).lower()
                    break

            # Try to match exercise against config demo refs
            matched_ref = None
            for cfg_base, cfg_parts, orig_ref in config_demos_parsed:
                if ex_base != cfg_base:
                    continue
                # Same base number; check sub-part overlap
                if not cfg_parts or not ex_parts:
                    matched_ref = orig_ref
                    break
                if set(cfg_parts) & set(ex_parts):
                    matched_ref = orig_ref
                    break

            if matched_ref and not is_demo:
                warnings.append(
                    f"  [{slug} w{week_num}] {ex_id}: matches config demo "
                    f"'{matched_ref}' but missing type: demo in frontmatter"
                )
            elif is_demo and not matched_ref:
                warnings.append(
                    f"  [{slug} w{week_num}] {ex_id}: has type: demo but "
                    f"no matching ref in config demo list {demo_refs}"
                )

    return warnings


# Main
# ---------------------------------------------------------------------------

def sync_viewers_to_output() -> int:
    """Copy hand-built viewers from courses/<slug>/viewers/ into OUTPUT_DIR.

    Viewers are tracked source-of-truth in the repo; output/ is gitignored.
    Build copies them in so the panel can embed them at render time.
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for viewers_dir in COURSES_DIR.glob("*/viewers"):
        if not viewers_dir.is_dir():
            continue
        for src in viewers_dir.glob("*.html"):
            dst = OUTPUT_DIR / src.name
            shutil.copy2(src, dst)
            dst.chmod(0o644)
            count += 1
    return count


def main():
    print("Building chalk panel...")

    courses_with_exercises = discover_courses(COURSES_DIR)

    if not courses_with_exercises:
        print("  No courses found.")

    # Generate proof viewers (markdown -> standalone HTML) before rendering,
    # so render_proof_tracker finds them on disk and links them.
    for config, _ in courses_with_exercises:
        n = generate_proof_viewers(config)
        if n:
            print(f"  {config.get('code', config.get('slug', '?'))}: wrote {n} proof viewer(s)")

    # Hand-built rich viewers in courses/<slug>/viewers/ override generated ones.
    # Run AFTER generate_proof_viewers so rich proofs win over auto-generated.
    n_viewers = sync_viewers_to_output()
    if n_viewers:
        print(f"  Synced {n_viewers} hand-built viewer(s) from courses/<slug>/viewers/ -> output/")

    # Render each course page
    course_pages = []
    for config, exercises in courses_with_exercises:
        slug = config.get("slug", "")
        code = config.get("code", slug)
        print(f"  {code}: {len(exercises)} exercises")
        course_pages.append(render_course_page(config, exercises))

    # Validate demo tagging
    all_warnings = []
    for config, exercises in courses_with_exercises:
        all_warnings.extend(validate_demos(config, exercises))
    if all_warnings:
        print(f"\n⚠ Demo validation warnings ({len(all_warnings)}):")
        for w in all_warnings:
            print(w)
        print()

    # Validate that every finalized exercise has an HTML viewer
    viewer_warnings = []
    for config, exercises in courses_with_exercises:
        viewer_warnings.extend(validate_viewers(config, exercises))
    if viewer_warnings:
        print(f"\n⚠ Missing HTML viewer ({len(viewer_warnings)} exercise(s)):")
        for w in viewer_warnings:
            print(w)
        print(
            "  Per the chalk:exercises skill, every finalized exercise needs\n"
            "  an output/{id}.html viewer. Load chalk:panel-design and create them.\n"
        )

    course_pages_html = "\n".join(course_pages)
    overview_html = render_overview(courses_with_exercises)
    css = render_css()

    # Build data JSON for JS
    panel_data = {
        "generated": datetime.now().isoformat(),
        "courses": [c for c, _ in courses_with_exercises],
    }
    data_json = json.dumps(panel_data, ensure_ascii=False, default=str)
    js = render_js(data_json)

    html = render_base(courses_with_exercises, course_pages_html, overview_html, css, js)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(html, encoding="utf-8")

    total = sum(len(exs) for _, exs in courses_with_exercises)
    print(f"\nPanel generated: {OUTPUT_FILE}")
    print(f"  {len(courses_with_exercises)} courses, {total} exercises")
    print(f"  Output size: {len(html):,} bytes")


if __name__ == "__main__":
    main()
