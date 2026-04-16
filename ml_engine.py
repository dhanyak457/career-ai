import json
import numpy as np

QUESTION_FEATURES = {
    "subject":   ["stem","arts","humanities","commerce"],
    "work":      ["tech","people","research","creative"],
    "strength":  ["analytical","communication","leadership","empathy"],
    "goal":      ["salary","impact","innovation","balance"],
    "env":       ["corporate","remote","field","academic"],
    "education": ["school","diploma","ug","pg"],
    "hours":     ["less_40","40_50","50_plus"],
    "team":      ["solo","small_team","large_team","any"],
}

ALL_FEATURES = [f"{q}_{v}" for q, vals in QUESTION_FEATURES.items() for v in vals]


def answers_to_vector(answers: dict) -> np.ndarray:
    vec = np.zeros(len(ALL_FEATURES))
    for q_id, val in answers.items():
        key = f"{q_id}_{val}"
        if key in ALL_FEATURES:
            vec[ALL_FEATURES.index(key)] = 1.0
    return vec


def career_to_vector(tags: list) -> np.ndarray:
    vec = np.zeros(len(ALL_FEATURES))
    for tag in tags:
        for i, feat in enumerate(ALL_FEATURES):
            if feat.endswith(f"_{tag}"):
                vec[i] = 1.0
    return vec


def cosine_similarity(a, b) -> float:
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na == 0 or nb == 0: return 0.0
    return float(np.dot(a, b) / (na * nb))


def compute_matches(answers: dict, careers: list) -> list:
    user_vec = answers_to_vector(answers)
    results = []
    for career in careers:
        tags = json.loads(career.tags or "[]")
        career_vec = career_to_vector(tags)
        sim = cosine_similarity(user_vec, career_vec)
        score = round(40 + sim * 56, 1)
        score = min(96, max(40, score))
        results.append({"career": career.to_dict(), "match_score": score})
    results.sort(key=lambda x: x["match_score"], reverse=True)
    return results


def compute_skill_gap(user_skills: list, career_skills: list) -> dict:
    user_lower = [s.lower() for s in user_skills]
    missing, partial, strong = [], [], []
    for skill in career_skills:
        sl = skill.lower()
        if any(sl in u or u in sl for u in user_lower):
            strong.append(skill)
        elif any(sl.split("/")[0].strip() in u for u in user_lower):
            partial.append(skill)
        else:
            missing.append(skill)
    total = len(career_skills) or 1
    readiness = round(((len(strong) + 0.5 * len(partial)) / total) * 100)
    return {
        "missing": missing, "partial": partial, "strong": strong,
        "readiness_pct": readiness,
        "total_skills": total,
    }
