from pathlib import Path
import json
if "Live Sandbox" not in Path("README.md").read_text(encoding="utf-8"):
    raise SystemExit("README marker missing")
print(json.dumps({"status": "not_required", "summary": "docs endgame not required for sandbox code-only validation", "justification": "Sandbox acceptance criteria only change executable proof files; README marker confirms validation context."}))
