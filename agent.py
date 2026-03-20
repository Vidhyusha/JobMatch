from config import MAX_ITERATIONS
from db_tool import db_tool
from web_search import web_search
from jd_scorer import jd_scorer
from parser import parse_command


class JobMatchAgent:

    def run(self, command):

        action, candidate = parse_command(command)

        if action != "EVALUATE":
            return "Invalid command. Try: 'Score Rahul for backend role'"

        context = ""
        result = {}

        for step in range(MAX_ITERATIONS):

            # Step decision logic
            if step == 0:
                decision = "web_search"

            elif step == 1:
                decision = "jd_scorer"

            elif step == 2:
                decision = "INSERT"

            elif step == 3:
                decision = "SELECT"

            else:
                break

            # Execute tools
            if decision == "web_search":
                result = web_search(candidate)

            elif decision == "jd_scorer":
                result = jd_scorer(candidate, result.get("summary", ""), command)

            elif decision == "INSERT":
                db_tool(
                    "INSERT",
                    candidate,
                    result["score"],
                    result["strengths"],
                    result["gaps"]
                )
                result = {"status": "Saved"}

            elif decision == "SELECT":
                result = db_tool("SELECT", candidate)

            context += f"\nStep {step}: {decision} → {result}"

        return self.final_answer(candidate, result)

    def final_answer(self, candidate, record):

        if not isinstance(record, tuple):
            return f"""
FINAL RESULT
------------
Candidate: {candidate}
Score: 50/100

✔ Strengths: Insufficient data
✘ Gaps: Unknown

👉 Recommendation: Request Resume
"""

        score = record[2]
        strengths = record[3].replace(",", " & ")
        gaps = record[4].replace(",", " & ")

        if score >= 75:
            decision = "Interview"
        elif score >= 60:
            decision = "Consider"
        elif score >= 45:
            decision = "Insufficient data"
        else:
            decision = "Reject"

        return f"""
FINAL RESULT
------------
Candidate: {candidate}
Score: {score}/100

✔ Strengths: {strengths}
✘ Gaps: {gaps}

👉 Recommendation: {decision}
"""