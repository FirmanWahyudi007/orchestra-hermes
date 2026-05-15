#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_ROOT = Path(os.environ.get("AI_COMPANY_RUNTIME_DIR", Path.cwd() / ".ai-company")).resolve()
DEFAULT_AGENTS = ["product", "cto", "cfo", "cmo", "coo", "legal", "auditor", "ceo"]
SPECIALISTS = ["product", "cto", "cfo", "cmo", "coo", "legal"]


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def read(path: Path, default: str = "") -> str:
    return path.read_text() if path.exists() else default


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(Path.cwd()))
    except ValueError:
        return str(path)


def preflight(agents: list[str]) -> None:
    if os.environ.get("AI_COMPANY_FAKE_AGENTS", "false").lower() == "true":
        return
    missing = [agent for agent in agents if subprocess.run(["bash", "-lc", f"command -v {agent}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode != 0]
    if missing:
        raise SystemExit(f"Missing agent command(s): {', '.join(missing)}. Create Hermes profiles first or ensure wrappers are on PATH.")
    if subprocess.run(["bash", "-lc", "command -v hermes"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode != 0:
        raise SystemExit("hermes CLI not found. Install Hermes first: https://hermes-agent.nousresearch.com")


def append_jsonl(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def load_status(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text())
    return {}


def save_status(path: Path, status: dict) -> None:
    write(path, json.dumps(status, ensure_ascii=False, indent=2) + "\n")


def render(template_path: Path, task_file: Path, out_dir: Path) -> str:
    template = template_path.read_text()
    task = task_file.read_text()
    company_memory = collect_company_memory()

    specialist_outputs = []
    for name in SPECIALISTS:
        p = out_dir / f"{name}.md"
        if p.exists():
            specialist_outputs.append(f"## {name.upper()}\n\n{p.read_text()}")

    auditor = read(out_dir / "auditor.md")
    text = template.replace("{{TASK_BRIEF}}", task)
    text = text.replace("{{COMPANY_MEMORY}}", company_memory)
    text = text.replace("{{SPECIALIST_OUTPUTS}}", "\n\n---\n\n".join(specialist_outputs))
    text = text.replace("{{AUDITOR_OUTPUT}}", auditor)
    return text


def collect_company_memory() -> str:
    mem_root = RUNTIME_ROOT / "company-memory"
    approved_dir = mem_root / "approved"
    files = sorted(approved_dir.glob("*.md"))
    if not files:
        # Backward-compatible fallback for older workspaces.
        files = sorted(mem_root.glob("*.md"))
    if not files:
        return "No approved company memory recorded yet."
    chunks = []
    for path in files:
        chunks.append(f"# {path.name}\n\n{path.read_text()}")
    return "\n\n---\n\n".join(chunks)


def out_file_for(agent: str, out_dir: Path) -> Path:
    return out_dir / ("ceo-final.md" if agent == "ceo" else f"{agent}.md")


def template_for(agent: str) -> Path:
    if agent == "auditor":
        return ROOT / "shared/templates/auditor-prompt.md"
    if agent == "ceo":
        return ROOT / "shared/templates/ceo-final-prompt.md"
    return ROOT / "shared/templates/agent-run-prompt.md"


def fake_agent_output(agent: str, task_file: Path) -> str:
    task = task_file.read_text()
    title = re.search(r"## Business Goal\n(.+)", task)
    goal = title.group(1).strip() if title else "Smoke test task"
    sections = {
        "product": ["### Product Summary", "### User Problem", "### MVP Scope", "### Feature List", "### Priority", "### Roadmap", "### Product Recommendation"],
        "cto": ["### Technical Summary", "### Recommended Architecture", "### Stack Recommendation", "### Implementation Plan", "### Security Risks", "### Estimated Effort", "### CTO Recommendation"],
        "cfo": ["### Financial Summary", "### Assumptions", "### Cost Estimate", "### Revenue Potential", "### Pricing Recommendation", "### Risks", "### CFO Recommendation"],
        "cmo": ["### Market Summary", "### Target Customer", "### Positioning", "### Offer", "### Channel Strategy", "### Campaign Plan", "### CMO Recommendation"],
        "coo": ["### Operations Summary", "### Timeline", "### Checklist", "### Owners", "### Dependencies", "### Blockers", "### COO Recommendation"],
        "legal": ["### Risk Summary", "### Legal/Compliance Concerns", "### Privacy/Data Concerns", "### Reputation Risks", "### Required Safeguards", "### Legal/Risk Recommendation"],
        "auditor": ["### Audit Summary", "### Contradictions", "### Missing Information", "### Risky Assumptions", "### Quality Score", "### Final Audit Recommendation"],
        "ceo": ["### Executive Summary", "### Delegation", "### Specialist Findings", "### CEO Decision", "### Risks", "### Next Actions"],
    }
    body = [f"# FAKE {agent.upper()} OUTPUT", "", f"Goal: {goal}", "", "Mode: fake-agent smoke test, no model/token used.", ""]
    for s in sections.get(agent, ["### Summary"]):
        body += [s, f"Placeholder {agent} response for pipeline verification.", ""]
    return "\n".join(body)


def run_agent(agent: str, task_file: Path, out_dir: Path, log_dir: Path, status: dict, status_file: Path, retries: int) -> bool:
    if agent not in DEFAULT_AGENTS:
        raise SystemExit(f"Unknown agent: {agent}")

    out_file = out_file_for(agent, out_dir)
    prompt_file = out_dir / f"{agent}.prompt.md"
    log_file = log_dir / f"{agent}.log"
    write(prompt_file, render(template_for(agent), task_file, out_dir))

    if os.environ.get("AI_COMPANY_FAKE_AGENTS", "false").lower() == "true":
        write(out_file, fake_agent_output(agent, task_file))
        status["agents"][agent] = {"status": "done", "started_at": now(), "finished_at": now(), "attempts": 0, "duration_seconds": 0, "output": str(out_file), "mode": "fake"}
        save_status(status_file, status)
        append_jsonl(log_dir / "events.jsonl", {"ts": now(), "event": "agent_done", "agent": agent, "mode": "fake"})
        print(f"✅ {agent} fake -> {display_path(out_file)}")
        return True

    status["agents"][agent] = {"status": "running", "started_at": now(), "attempts": 0, "output": str(out_file)}
    save_status(status_file, status)
    append_jsonl(log_dir / "events.jsonl", {"ts": now(), "event": "agent_started", "agent": agent})

    cmd = [agent, "chat", "-Q", "-q", prompt_file.read_text()]
    last_err = ""
    for attempt in range(1, retries + 2):
        status["agents"][agent]["attempts"] = attempt
        save_status(status_file, status)
        started = time.time()
        with log_file.open("a") as lf:
            lf.write(f"\n--- attempt {attempt} {now()} ---\n")
            proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=ROOT)
            lf.write(proc.stdout)
        duration = round(time.time() - started, 2)

        if proc.returncode == 0 and proc.stdout.strip():
            write(out_file, proc.stdout)
            status["agents"][agent] = {
                "status": "done",
                "started_at": status["agents"][agent].get("started_at"),
                "finished_at": now(),
                "attempts": attempt,
                "duration_seconds": duration,
                "output": str(out_file),
            }
            save_status(status_file, status)
            append_jsonl(log_dir / "events.jsonl", {"ts": now(), "event": "agent_done", "agent": agent, "attempt": attempt, "duration_seconds": duration})
            print(f"✅ {agent} -> {display_path(out_file)} ({duration}s)")
            return True

        last_err = proc.stdout[-2000:]
        append_jsonl(log_dir / "events.jsonl", {"ts": now(), "event": "agent_failed_attempt", "agent": agent, "attempt": attempt, "returncode": proc.returncode})
        if attempt <= retries:
            print(f"⚠️  {agent} failed attempt {attempt}; retrying")
            time.sleep(2 * attempt)

    write(out_file, f"# {agent.upper()} SKIPPED\n\nAgent failed after {retries + 1} attempt(s). Pipeline continued so Auditor/CEO can evaluate incomplete inputs.\n\nLast error:\n\n```txt\n{last_err}\n```\n")
    status["agents"][agent] = {
        "status": "skipped",
        "started_at": status["agents"][agent].get("started_at"),
        "finished_at": now(),
        "attempts": retries + 1,
        "output": str(out_file),
        "error": last_err[-500:],
    }
    save_status(status_file, status)
    append_jsonl(log_dir / "events.jsonl", {"ts": now(), "event": "agent_skipped", "agent": agent})
    print(f"⚠️  {agent} skipped -> {display_path(out_file)}")
    return True


def write_summary(task_id: str, task_file: Path, out_dir: Path, status: dict) -> None:
    lines = [
        f"# Run Summary — {task_id}",
        "",
        f"Task: `{task_file}`",
        f"Status: `{status.get('status')}`",
        f"Started: `{status.get('started_at')}`",
        f"Finished: `{status.get('finished_at', '')}`",
        "",
        "## Agents",
        "",
    ]
    for agent, info in status.get("agents", {}).items():
        lines.append(f"- {agent}: `{info.get('status')}` attempts={info.get('attempts')} output=`{Path(info.get('output', '')).name}`")
    lines += ["", "## Final Output", "", "See `ceo-final.md`." if (out_dir / "ceo-final.md").exists() else "CEO final output not created."]
    write(out_dir / "summary.md", "\n".join(lines) + "\n")


def maybe_update_memory(task_id: str, out_dir: Path) -> None:
    final = read(out_dir / "ceo-final.md")
    if not final:
        return
    summary = [
        f"# {task_id}",
        "",
        "Draft memory generated from CEO final output.",
        "Review it, then run:",
        f"`aioco memory approve {task_id}` or `aioco memory reject {task_id}`",
        "",
        final[:4000],
        "",
    ]
    write(RUNTIME_ROOT / "company-memory" / "draft" / f"{task_id}-decision.md", "\n".join(summary))


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: ./scripts/run-task shared/tasks/YYYYMMDD-001.md [agent ...]", file=sys.stderr)
        return 1

    task_file = Path(sys.argv[1]).expanduser().resolve()
    if not task_file.exists():
        print(f"Task file not found: {task_file}", file=sys.stderr)
        return 1

    agents = sys.argv[2:] or DEFAULT_AGENTS
    preflight(agents)

    task_id = task_file.stem
    out_dir = RUNTIME_ROOT / "outputs" / task_id
    log_dir = RUNTIME_ROOT / "logs" / task_id
    out_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)

    status_file = out_dir / "status.json"
    status = load_status(status_file) or {
        "task_id": task_id,
        "task_file": str(task_file),
        "status": "running",
        "started_at": now(),
        "agents": {},
    }
    status["status"] = "running"
    status["updated_at"] = now()
    save_status(status_file, status)

    retries = int(os.environ.get("AI_COMPANY_RETRIES", "1"))
    print(f"AI Company OS run: {task_id}")
    print(f"Agents: {', '.join(agents)}")
    print(f"Output: {out_dir}")

    ok = True
    for agent in agents:
        if not run_agent(agent, task_file, out_dir, log_dir, status, status_file, retries):
            ok = False
            if os.environ.get("AI_COMPANY_CONTINUE_ON_ERROR", "false").lower() != "true":
                break

    status["status"] = "done" if ok else "failed"
    status["finished_at"] = now()
    status["updated_at"] = now()
    save_status(status_file, status)
    write_summary(task_id, task_file, out_dir, status)
    maybe_update_memory(task_id, out_dir)
    print(f"Summary: {out_dir / 'summary.md'}")
    print(f"Status: {status_file}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
