#!/usr/bin/env python3
"""Always-On Ops Agent: incident triage and compliance drift using the Claude API.

Usage:
    python ops_agent.py triage        # triage all open incidents
    python ops_agent.py compliance    # check contracts against compliance-policy.md
    python ops_agent.py all
Requires: pip install anthropic python-dotenv ; put ANTHROPIC_API_KEY=... in .env.
Writes reports/triage-<date>.md and reports/compliance-<date>.md. Never acts on systems.
"""
import json
import sys
from datetime import date
from pathlib import Path

import anthropic
from dotenv import load_dotenv

load_dotenv()  # reads ANTHROPIC_API_KEY from a .env file next to this script

ROOT = Path(__file__).parent
MODEL = "claude-sonnet-5-5"
client = anthropic.Anthropic()

SYSTEM = """You are the Always-On Ops Agent for a synthetic enterprise (all data is fictional).
Do not invent facts. If evidence is missing, say what is missing. Keep 'suspected' and
'confirmed' claims clearly separate. Recommend actions; never claim to have performed them."""

TRIAGE_PROMPT = """Triage this incident.
1. Assign severity SEV1-SEV4 with a one-sentence justification (customer impact, users, scope).
2. Correlate with the deploys: flag any deploy to the affected service shortly before opened_at;
   note rollback_available and last_known_good.
3. Match against the runbooks. Cite the runbook and its steps, respect its "Don't" list; if none fits, say so.
4. Output a markdown triage note: severity, suspected root cause, evidence, recommended next action,
   suggested owner/team.

## Incident
{issue}

## Recent deploys
{deploys}

## Runbooks
{runbooks}
"""

COMPLIANCE_PROMPT = """Check this contract against every rule in the policy (data residency, audit rights,
termination, liability cap, subprocessors, breach notification, governing law).
Output a markdown table per contract: rule | verdict (compliant / violation / silent) | exact clause quoted.
Silence counts as a violation where the policy says so. End with violations ranked by risk.

## Policy
{policy}

## Contract: {name}
{contract}
"""


def ask(prompt: str) -> str:
    msg = client.messages.create(
        model=MODEL, max_tokens=4000, system=SYSTEM,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(b.text for b in msg.content if b.type == "text")


def triage() -> Path:
    deploys = (ROOT / "deploys/recent.json").read_text(encoding="utf-8")
    runbooks = "\n\n".join(
        f"### {p.name}\n{p.read_text(encoding='utf-8')}" for p in sorted((ROOT / "runbooks").glob("*.md"))
    )
    out = [f"# Incident triage - {date.today()}\n"]
    for p in sorted((ROOT / "issues").glob("*.json")):
        issue = json.loads(p.read_text(encoding="utf-8"))
        if issue.get("status") != "open":
            continue
        print(f"Triaging {issue['id']}...")
        note = ask(TRIAGE_PROMPT.format(issue=json.dumps(issue, indent=2), deploys=deploys, runbooks=runbooks))
        out.append(f"## {issue['id']} - {issue['title']}\n\n{note}\n")
    return write("triage", out)


def compliance() -> Path:
    policy = (ROOT / "compliance-policy.md").read_text(encoding="utf-8")
    out = [f"# Compliance drift - {date.today()}\n"]
    for p in sorted((ROOT / "contracts").glob("*.md")):
        print(f"Checking {p.name}...")
        res = ask(COMPLIANCE_PROMPT.format(policy=policy, name=p.name, contract=p.read_text(encoding="utf-8")))
        out.append(f"## {p.name}\n\n{res}\n")
    return write("compliance", out)


def write(kind: str, parts: list) -> Path:
    path = ROOT / "reports" / f"{kind}-{date.today()}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote {path}")
    return path


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("triage", "all"):
        triage()
    if mode in ("compliance", "all"):
        compliance()
    if mode not in ("triage", "compliance", "all"):
        sys.exit(__doc__)
