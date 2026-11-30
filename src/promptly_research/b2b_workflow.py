"""Human-in-the-loop B2B outreach drafting from user-supplied evidence."""
from __future__ import annotations
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class OutreachRequest:
    company_name: str
    recipient_role: str
    evidence_points: tuple[str, ...]
    problem_hypothesis: str
    call_to_action: str = "Would a brief, no-obligation discussion be useful?"


def _clean(text: str, limit: int = 500) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()[:limit]


def draft_outreach(request: OutreachRequest) -> dict[str, str | list[str] | bool]:
    """Draft only; never sends, scrapes, or invents company facts."""
    company = _clean(request.company_name, 120)
    role = _clean(request.recipient_role, 120) or "team"
    evidence = [_clean(x, 240) for x in request.evidence_points if _clean(x, 240)]
    hypothesis = _clean(request.problem_hypothesis, 300)
    cta = _clean(request.call_to_action, 200) or "Would a brief discussion be useful?"
    if not company:
        raise ValueError("company_name is required")
    if not evidence:
        opening = f"I am reaching out to learn whether our work may be relevant to {company}."
    else:
        opening = f"I noticed the following public or user-provided context about {company}: " + "; ".join(evidence[:2]) + "."
    if hypothesis:
        middle = f"One hypothesis—not a verified fact—is that {hypothesis}."
    else:
        middle = "I would value a quick conversation to understand whether this is relevant to your current priorities."
    body = f"Hi {role},\n\n{opening}\n\n{middle}\n\n{cta}\n\nBest,\n[Your name]"
    return {"company_name": company, "recipient_role": role, "evidence_used": evidence,
            "draft": body, "requires_human_review": True,
            "guardrail": "Draft only. Validate every factual assertion and outreach permission before use."}
