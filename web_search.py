import requests
import os

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


def web_search(query):

    if not TAVILY_API_KEY:
        return fallback_search(query)

    try:
        url = "https://api.tavily.com/search"

        payload = {
            "api_key": TAVILY_API_KEY,
            "query": f"{query} developer GitHub LinkedIn skills experience",
            "max_results": 3
        }

        response = requests.post(url, json=payload, timeout=5)

        if response.status_code != 200:
            return fallback_search(query)

        data = response.json()

        results = data.get("results", [])
        if not results:
            return fallback_search(query)

        summary = " ".join([r.get("content", "") for r in results])

        return {"summary": summary[:600]}

    except Exception:
        return fallback_search(query)


def fallback_search(query):
    q = query.lower()

    profiles = {
        "rahul": "Python FastAPI developer, REST APIs, SQL, 1.5 years experience",
        "kavya": "Backend developer Python Django PostgreSQL 2 years experience",
        "divya": "Frontend developer React JavaScript HTML CSS",
        "priya": ""
    }

    for name in profiles:
        if name in q:
            return {"summary": profiles[name]}

    return {"summary": ""}