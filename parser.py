import re

def parse_command(cmd):
    cmd_lower = cmd.lower()

    if "show all" in cmd_lower:
        return ("LIST", None)

    if "top" in cmd_lower:
        return ("TOP", None)

    if "delete" in cmd_lower:
        name = cmd_lower.replace("delete", "").strip()
        return ("DELETE", name)

    if "show me" in cmd_lower:
        name = cmd_lower.replace("show me", "").strip()
        return ("SELECT", name)

    match = re.search(r"(score|evaluate)\s+(.*?)\s+for", cmd_lower)
    if match:
        return ("EVALUATE", match.group(2).strip())

    match_simple = re.search(r"(score|evaluate)\s+([a-zA-Z]+)", cmd_lower)
    if match_simple:
        return ("EVALUATE", match_simple.group(2).strip())

    return ("UNKNOWN", None)