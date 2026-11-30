import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from promptly_research.b2b_workflow import OutreachRequest, draft_outreach
import json
request = OutreachRequest(
    company_name="Example Robotics",
    recipient_role="Head of Operations",
    evidence_points=("The team publicly described a warehouse automation pilot.", "The company careers page lists robotics integration roles."),
    problem_hypothesis="teams running more pilots may need consistent evaluation and monitoring",
)
print(json.dumps(draft_outreach(request), indent=2))
