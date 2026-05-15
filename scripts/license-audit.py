#!/usr/bin/env python3
from __future__ import annotations

from datetime import datetime
from importlib import metadata
from pathlib import Path
import argparse
import os
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_ROOT = Path(os.environ.get("AI_COMPANY_RUNTIME_DIR", Path.cwd() / ".ai-company")).resolve()
FORBIDDEN_RE = re.compile(r"\b(AGPL|GPL|LGPL|SSPL)\b", re.I)
UNKNOWN_RE = re.compile(r"\bUNKNOWN\b", re.I)

# AI Company OS currently uses Python stdlib + external Hermes CLI commands.
# These are not vendored or redistributed by this project. Keep explicit review
# records here when adding real package dependencies.
REVIEWED_EXTERNAL_TOOLS = {
    "hermes-agent": "MIT (external CLI; not vendored)",
    "chromium-browser": "BSD-style/MIT/LGPL components (external system browser; not vendored)",
}


def runtime_out_dir() -> Path:
    out = RUNTIME_ROOT / "outputs" / "license-audit"
    out.mkdir(parents=True, exist_ok=True)
    return out


def find_project_dependency_files() -> list[Path]:
    names = [
        "requirements.txt",
        "requirements-dev.txt",
        "pyproject.toml",
        "poetry.lock",
        "Pipfile",
        "Pipfile.lock",
        "package.json",
        "pnpm-lock.yaml",
        "package-lock.json",
        "yarn.lock",
    ]
    found: list[Path] = []
    for name in names:
        path = ROOT / name
        if path.exists():
            found.append(path)
    return found


def read_project_deps() -> list[str]:
    deps: list[str] = []
    req = ROOT / "requirements.txt"
    if req.exists():
        for line in req.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                deps.append(line)
    return deps


def license_for_distribution(name: str) -> tuple[str, str, str]:
    clean = re.split(r"[<>=!~\[]", name, maxsplit=1)[0].strip()
    try:
        dist = metadata.distribution(clean)
    except metadata.PackageNotFoundError:
        return clean, "not-installed", "UNKNOWN"
    meta = dist.metadata
    license_text = meta.get("License") or ""
    classifiers = [c for c in meta.get_all("Classifier") or [] if c.startswith("License ::")]
    lic = license_text.strip() or "; ".join(classifiers) or "UNKNOWN"
    return meta.get("Name") or clean, dist.version or "UNKNOWN", lic.replace("\n", " ")[:300]


def audit_project() -> tuple[str, int]:
    out = runtime_out_dir()
    report = out / "report.md"
    dep_files = find_project_dependency_files()
    deps = read_project_deps()
    rows = [license_for_distribution(dep) for dep in deps]
    flagged = [(n, v, l) for n, v, l in rows if FORBIDDEN_RE.search(l) or UNKNOWN_RE.search(l)]

    lines = [
        "# AI Company OS License Audit",
        "",
        f"Generated: {datetime.now().isoformat()}",
        f"Project root: `{ROOT}`",
        f"Runtime root: `{RUNTIME_ROOT}`",
        "",
        "## Scope",
        "",
        "This audit is project-scoped. It checks dependencies declared by AI Company OS itself, not the entire Hermes/Python environment used to run the tool.",
        "",
        "AI Company OS currently ships as shell/Python-stdlib scripts plus external Hermes profile commands.",
        "",
        "## Dependency files found",
        "",
    ]
    if dep_files:
        lines.extend(f"- `{p.relative_to(ROOT)}`" for p in dep_files)
    else:
        lines.append("- None")

    lines += [
        "",
        "## Declared Python package dependencies",
        "",
        "| Package | Version | License |",
        "|---|---:|---|",
    ]
    if rows:
        for name, version, lic in rows:
            lines.append(f"| {name} | {version} | {lic.replace('|', '/')} |")
    else:
        lines.append("| None | - | stdlib only |")

    lines += [
        "",
        "## Reviewed external tools",
        "",
        "| Tool | Review note |",
        "|---|---|",
    ]
    for tool, note in REVIEWED_EXTERNAL_TOOLS.items():
        lines.append(f"| {tool} | {note} |")

    lines += ["", "## Flagged items", ""]
    if flagged:
        for name, version, lic in flagged:
            lines.append(f"- {name} {version}: {lic}")
    else:
        lines.append("No GPL/AGPL/LGPL/SSPL/UNKNOWN declared project dependencies detected.")

    lines += [
        "",
        "## Result",
        "",
        "PASS" if not flagged else "REVIEW REQUIRED",
        "",
        "Note: run `aioco license-audit --environment` only for debugging host environment packages; it is not release scope.",
    ]
    report.write_text("\n".join(lines) + "\n")
    return str(report), (2 if flagged else 0)


def audit_environment() -> tuple[str, int]:
    out = runtime_out_dir()
    report = out / "environment-report.md"
    rows = []
    for dist in sorted(metadata.distributions(), key=lambda d: (d.metadata.get("Name") or "").lower()):
        name = dist.metadata.get("Name") or "UNKNOWN"
        version = dist.version or "UNKNOWN"
        license_text = dist.metadata.get("License") or ""
        classifiers = [c for c in dist.metadata.get_all("Classifier") or [] if c.startswith("License ::")]
        lic = license_text.strip() or "; ".join(classifiers) or "UNKNOWN"
        rows.append((name, version, lic.replace("\n", " ")[:300]))
    flagged = [(n, v, l) for n, v, l in rows if FORBIDDEN_RE.search(l) or UNKNOWN_RE.search(l)]
    lines = [
        "# Host Environment License Audit",
        "",
        f"Generated: {datetime.now().isoformat()}",
        "",
        "This is diagnostic only. It scans the active Python environment and may include packages not shipped with AI Company OS.",
        "",
        "| Package | Version | License |",
        "|---|---:|---|",
    ]
    for name, version, lic in rows:
        lines.append(f"| {name} | {version} | {lic.replace('|', '/')} |")
    lines += ["", "## Flagged items", ""]
    if flagged:
        lines.extend(f"- {n} {v}: {l}" for n, v, l in flagged)
    else:
        lines.append("No flagged host environment packages.")
    report.write_text("\n".join(lines) + "\n")
    return str(report), (2 if flagged else 0)


def main() -> int:
    parser = argparse.ArgumentParser(description="AI Company OS license audit")
    parser.add_argument("--environment", action="store_true", help="diagnostic scan of active Python environment")
    args = parser.parse_args()
    path, code = audit_environment() if args.environment else audit_project()
    print(path)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
