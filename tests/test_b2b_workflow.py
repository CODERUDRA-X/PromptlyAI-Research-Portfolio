import pytest
from promptly_research.b2b_workflow import OutreachRequest, draft_outreach


def test_draft_uses_only_supplied_evidence_and_requires_review():
    result = draft_outreach(OutreachRequest("Acme", "Operations Lead", ("Company posted a public automation role.",), "they may be expanding automation"))
    assert "Company posted a public automation role." in result["draft"]
    assert result["requires_human_review"] is True
    assert "not a verified fact" in result["draft"]


def test_company_required():
    with pytest.raises(ValueError):
        draft_outreach(OutreachRequest("", "CEO", (), ""))
