import re


def extract_skills(text):
    skills_map = {
        "python": ["python"],
        "java": ["java"],
        "javascript": ["javascript", "js"],
        "react": ["react"],
        "sql": ["sql", "mysql", "postgres", "postgresql"],
        "api": ["api", "rest", "restful"],
        "backend": ["backend"],
        "frontend": ["frontend", "html", "css"],
        "django": ["django"],
        "flask": ["flask"],
        "fastapi": ["fastapi"],
        "docker": ["docker"],
        "aws": ["aws"]
    }

    text = text.lower()
    found = []

    for skill, keywords in skills_map.items():
        if any(k in text for k in keywords):
            found.append(skill)

    return found


def extract_experience(text):
    match = re.search(r"(\d+(\.\d+)?)\s*(years|yrs)", text.lower())
    return float(match.group(1)) if match else 0


def jd_scorer(candidate, profile, command):

    profile_skills = extract_skills(profile)
    command_skills = extract_skills(command)

    all_skills = list(set(profile_skills + command_skills))
    experience = extract_experience(profile)

    # detect role
    role = "backend"
    if "frontend" in command.lower():
        role = "frontend"

    if role == "backend":
        required = ["python", "api", "sql"]
    else:
        required = ["javascript", "react", "frontend"]

    matched = [s for s in required if s in all_skills]
    missing = [s for s in required if s not in all_skills]

    match_ratio = len(matched) / len(required)

    # base scoring
    if not profile:
        score = 50
    elif match_ratio == 1:
        score = 80
    elif match_ratio >= 0.66:
        score = 70
    elif match_ratio >= 0.33:
        score = 60
    else:
        score = 50

    # ✅ experience bonus
    if experience >= 3:
        score += 5
    elif experience >= 1:
        score += 3

    # ✅ wrong domain penalty
    if role == "backend" and "react" in all_skills and "python" not in all_skills:
        score = min(score, 40)

    if role == "frontend" and "python" in all_skills and "react" not in all_skills:
        score = min(score, 40)

    score = min(score, 100)

    return {
        "score": score,
        "strengths": matched if matched else ["No strong match"],
        "gaps": missing if missing else ["None"]
    }