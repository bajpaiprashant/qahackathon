#!/usr/bin/env python3
"""
Interactive setup wizard — generate a config file for ANY web application.

Usage:
    python setup_new_app.py

Walks the user through entering their app's URL, login details, and
requirements sources, then writes a ready-to-use config JSON that can be
passed straight to generic_orchestrator.py.
"""

import json
import os
import re
import sys
from pathlib import Path


# ────────────────────────────────────────────────────────────────────────────
# Helpers
# ────────────────────────────────────────────────────────────────────────────

def ask(prompt: str, default: str = "", required: bool = False) -> str:
    """Prompt the user for input, returning default on empty enter."""
    suffix = f" [{default}]" if default else (" (required)" if required else " (optional, enter to skip)")
    while True:
        value = input(f"  {prompt}{suffix}: ").strip()
        if value:
            return value
        if default:
            return default
        if required:
            print("    ✗  This field is required.")
            continue
        return ""


def ask_bool(prompt: str, default: bool = True) -> bool:
    d = "Y/n" if default else "y/N"
    raw = input(f"  {prompt} [{d}]: ").strip().lower()
    if not raw:
        return default
    return raw in ("y", "yes", "1", "true")


def ask_choice(prompt: str, choices: list[str], default: str = "") -> str:
    numbered = "\n".join(f"    {i+1}. {c}" for i, c in enumerate(choices))
    print(f"  {prompt}:")
    print(numbered)
    default_idx = choices.index(default) + 1 if default in choices else 1
    while True:
        raw = input(f"  Enter number [{default_idx}]: ").strip()
        if not raw:
            return choices[default_idx - 1]
        if raw.isdigit() and 1 <= int(raw) <= len(choices):
            return choices[int(raw) - 1]
        print("    ✗  Invalid choice.")


def header(text: str):
    width = 60
    print()
    print("─" * width)
    print(f"  {text}")
    print("─" * width)


# ────────────────────────────────────────────────────────────────────────────
# Section collectors
# ────────────────────────────────────────────────────────────────────────────

def collect_app() -> dict:
    header("1 / 6 — Application details")
    name = ask("App name (e.g. Shopify Admin, Jira, MyApp)", required=True)
    app_type = ask_choice("App type", ["spa", "mpa", "hybrid"], default="spa")
    description = ask("Short description", default=f"{name} web application")
    framework = ask("Frontend framework", default="React")
    return {"name": name, "type": app_type, "description": description, "framework": framework}


def collect_target() -> dict:
    header("2 / 6 — Target URL & credentials")
    base_url = ask("Base URL (e.g. http://localhost:3000)", required=True).rstrip("/")
    username = ask("Username / email")
    password = ask("Password")
    login_url = ask("Login path", default="/login")
    post_pattern = ask("URL glob pattern after successful login", default="**/dashboard/**")

    target: dict = {"base_url": base_url, "login_url": login_url, "post_login_url_pattern": post_pattern}
    if username:
        target["username"] = username
    if password:
        target["password"] = password
    return target


def collect_requirements() -> dict:
    header("3 / 6 — Requirements sources")
    print("  Add docs URLs, local files, or plain text snippets.")
    print("  Press Enter with an empty URL to stop.\n")

    sources = []
    while True:
        src_type = ask_choice("Source type", ["url", "file", "text", "confluence_page", "jira_epic"], default="url")
        if src_type == "url":
            value = ask("URL")
        elif src_type == "file":
            value = ask("Relative file path (e.g. ./requirements/spec.md)")
        elif src_type == "text":
            value = ask("Paste text (single line summary or short snippet)")
        elif src_type == "confluence_page":
            value = ask("Confluence page ID or title")
        else:  # jira_epic
            value = ask("Jira epic key (e.g. PROJ-123)")

        if not value:
            break
        label = ask(f"Label for this source", default=value[:40])
        sources.append({"type": src_type, "value": value, "label": label})
        if not ask_bool("Add another requirements source?", default=False):
            break

    api_sources = []
    if ask_bool("Add API schema sources? (OpenAPI / REST docs)"):
        while True:
            url = ask("API doc URL")
            if not url:
                break
            label = ask("Label", default=url[:40])
            api_sources.append({"type": "url", "value": url, "label": label})
            if not ask_bool("Add another API source?", default=False):
                break

    result: dict = {"sources": sources}
    if api_sources:
        result["api_schema_sources"] = api_sources
    return result


def collect_pages(base_url: str) -> list[dict]:
    header("4 / 6 — Pages to capture and test")
    print("  List each page you want the agent to visit and test.")
    print("  Use {ID} as a placeholder in URLs that need a real record ID.")
    print("  Press Enter with an empty ID to stop.\n")

    pages = []
    while True:
        page_id = ask("Page ID (e.g. products_list, product_detail)")
        if not page_id:
            break
        url = ask(f"Relative URL for '{page_id}' (e.g. /products or /products/{{ID}})", required=True)
        description = ask("Description", default=page_id.replace("_", " ").title())
        requires_id = "{ID}" in url or ask_bool("Does this page require a real record ID?", default=False)
        page: dict = {"id": page_id, "url": url, "description": description}
        if requires_id:
            page["requires_id"] = True
            id_source = ask("URL of the list page to extract an ID from", default=re.sub(r"/\{ID\}.*", "", url))
            page["id_source_url"] = id_source
        pages.append(page)
        if not ask_bool("Add another page?", default=True):
            break

    return pages


def collect_test_areas() -> list[str]:
    header("5 / 6 — Test focus areas")
    print("  Describe what the agent should focus on (one per line).")
    print("  Press Enter on an empty line to finish.\n")
    areas = []
    while True:
        area = input("  Focus area: ").strip()
        if not area:
            break
        areas.append(area)
    return areas if areas else ["Core CRUD operations", "Form validation", "Negative scenarios"]


def collect_integrations() -> tuple[dict, dict]:
    header("6 / 6 — Jira & Confluence (optional)")
    jira: dict = {}
    confluence: dict = {}

    if ask_bool("Configure Jira integration?", default=False):
        jira["project_key"] = ask("Jira project key (e.g. QA)", required=True)
        jira["issue_type"] = ask("Issue type", default="Test")

    if ask_bool("Configure Confluence integration?", default=False):
        confluence["space_key"] = ask("Confluence space key (e.g. QA)", required=True)
        confluence["page_title"] = ask("Page title for test plan", default="QA Test Plan")
        parent = ask("Parent page title (optional)")
        if parent:
            confluence["parent_page"] = parent

    return jira, confluence


# ────────────────────────────────────────────────────────────────────────────
# URL pattern auto-generator
# ────────────────────────────────────────────────────────────────────────────

def auto_url_patterns(pages: list[dict]) -> list[dict]:
    """Derive basic URL patterns from page definitions."""
    patterns = []
    seen = set()
    for page in pages:
        url = page["url"]
        # Replace {ID} with a capture group
        regex = re.sub(r"\{ID\}", r"(\\\\d+)", url)
        # Escape other special regex chars (except already-escaped ones)
        regex = regex.replace("?", "\\?")
        # Ensure it anchors from the start
        if not regex.startswith("^"):
            regex = "^" + regex

        if regex in seen:
            continue
        seen.add(regex)

        entry: dict = {"pattern": regex, "type": page["id"]}
        if "{ID}" in url:
            entry["id_group"] = 1
        patterns.append(entry)

    return patterns


# ────────────────────────────────────────────────────────────────────────────
# Main
# ────────────────────────────────────────────────────────────────────────────

def main():
    print()
    print("╔══════════════════════════════════════════════════════╗")
    print("║  QA Automation — New App Setup Wizard                ║")
    print("║  Generates a config for generic_orchestrator.py      ║")
    print("╚══════════════════════════════════════════════════════╝")
    print()
    print("  Answer the prompts below. Press Ctrl-C at any time to cancel.")

    try:
        app = collect_app()
        target = collect_target()
        requirements = collect_requirements()
        pages = collect_pages(target["base_url"])
        url_patterns = auto_url_patterns(pages)
        test_areas = collect_test_areas()
        jira, confluence = collect_integrations()
    except KeyboardInterrupt:
        print("\n\n  Setup cancelled.")
        sys.exit(0)

    # ── Build config ──────────────────────────────────────────────────────
    slug = re.sub(r"[^a-z0-9]+", "_", app["name"].lower()).strip("_")
    config: dict = {
        "_comment": f"Generated by setup_new_app.py for {app['name']}",
        "app": app,
        "target": target,
        "requirements": requirements,
    }
    if pages:
        config["pages"] = pages
    if url_patterns:
        config["url_patterns"] = url_patterns
    if test_areas:
        config["test_areas"] = test_areas
    if jira:
        config["jira"] = jira
    if confluence:
        config["confluence"] = confluence

    # ── Write file ────────────────────────────────────────────────────────
    out_dir = Path(__file__).parent / "config"
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / f"{slug}.config.json"

    # Avoid overwriting without confirmation
    if out_path.exists():
        if not ask_bool(f"\n  {out_path.name} already exists. Overwrite?", default=False):
            # Find a free name
            i = 2
            while (out_dir / f"{slug}_{i}.config.json").exists():
                i += 1
            out_path = out_dir / f"{slug}_{i}.config.json"

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)

    print()
    print("  ✓  Config written to:", out_path)
    print()
    print("  Next steps:")
    print(f"    1. Review / tweak: {out_path}")
    print(f"    2. Run the orchestrator:")
    print(f"       python generic_orchestrator.py --config {out_path.name}")
    print()


if __name__ == "__main__":
    main()
