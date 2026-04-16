from flask import Blueprint, request, jsonify
from models import QuizResult, Career, Bookmark, SkillProgress, User

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/stats", methods=["GET"])
def stats():
    total_quizzes = QuizResult.query.count()
    total_careers = Career.query.count()
    total_users = User.query.count()
    results = QuizResult.query.order_by(QuizResult.created_at.desc()).limit(100).all()
    career_counts = {}
    for r in results:
        if r.top_career:
            career_counts[r.top_career] = career_counts.get(r.top_career, 0) + 1
    top_careers = sorted(career_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    avg_score = 0
    if results:
        scores = [r.match_score for r in results if r.match_score]
        avg_score = round(sum(scores)/len(scores), 1) if scores else 0
    return jsonify({
        "total_quizzes": total_quizzes,
        "total_careers": total_careers,
        "total_users": total_users,
        "avg_match_score": avg_score,
        "top_careers": [{"name":n,"count":c} for n,c in top_careers],
        "recent_results": [r.to_dict() for r in results[:10]],
    })
