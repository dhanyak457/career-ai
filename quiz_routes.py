from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity, jwt_required
from database import db
from models import Career, QuizResult, User
from ml_engine import compute_matches, compute_skill_gap
import json

quiz_bp = Blueprint("quiz", __name__)

QUESTIONS = [
  {"id":"skill_level","question":"What is your current professional level?","options":[
    {"icon":"🌱","label":"Entry Level (0-2 yrs)","sub":"Starting your career journey","value":"entry"},
    {"icon":"📈","label":"Mid Level (2-5 yrs)","sub":"Some experience & expertise","value":"mid"},
    {"icon":"⭐","label":"Senior (5-10 yrs)","sub":"Extensive experience & skills","value":"senior"},
    {"icon":"🏆","label":"Executive (10+ yrs)","sub":"Leadership & strategy focus","value":"executive"}]},
  {"id":"career_domain","question":"Which career domain interests you most?","options":[
    {"icon":"💻","label":"Technology & IT","sub":"Software, data, cloud, AI/ML","value":"tech"},
    {"icon":"💼","label":"Business & Finance","sub":"Finance, accounting, management","value":"business"},
    {"icon":"🎨","label":"Creative & Design","sub":"UX/UI, graphics, animation","value":"creative"},
    {"icon":"🏥","label":"Healthcare & Science","sub":"Medicine, research, pharmacy","value":"healthcare"}]},
  {"id":"work_style","question":"How do you prefer to work in your career?","options":[
    {"icon":"🧩","label":"Problem Solver","sub":"Analyze data, find solutions","value":"analytical"},
    {"icon":"👥","label":"People Focused","sub":"Team, collaboration, support","value":"people"},
    {"icon":"🎯","label":"Goal Driven","sub":"Results, metrics, achievements","value":"goal_driven"},
    {"icon":"🌱","label":"Growth Oriented","sub":"Learning, development, innovation","value":"growth"}]},
  {"id":"career_priority","question":"What is your top career priority?","options":[
    {"icon":"💰","label":"High Income","sub":"Maximize earning potential","value":"salary"},
    {"icon":"🚀","label":"Career Growth","sub":"Advancement & progression","value":"growth"},
    {"icon":"⚖️","label":"Work-Life Balance","sub":"Flexibility & personal time","value":"balance"},
    {"icon":"🌍","label":"Social Impact","sub":"Meaningful contribution","value":"impact"}]},
  {"id":"work_environment","question":"Which work environment suits your career goals?","options":[
    {"icon":"🏢","label":"Corporate / Startup","sub":"Fast-paced, entrepreneurial","value":"corporate"},
    {"icon":"🏠","label":"Remote / Hybrid","sub":"Flexible location, independent","value":"remote"},
    {"icon":"🏭","label":"Manufacturing / Field","sub":"Hands-on, technical, site-based","value":"field"},
    {"icon":"🎓","label":"Government / Non-Profit","sub":"Stable, mission-driven","value":"public_sector"}]},
  {"id":"education_qualification","question":"What is your highest / target qualification?","options":[
    {"icon":"🏫","label":"12th / High School","sub":"Secondary education","value":"school"},
    {"icon":"📜","label":"Diploma / Certificate","sub":"Vocational/technical","value":"diploma"},
    {"icon":"🎓","label":"Bachelor's Degree","sub":"B.Tech / B.Sc / B.A / B.Com","value":"bachelor"},
    {"icon":"🏅","label":"Master's+ Degree","sub":"MBA / M.Tech / M.Sc / PhD","value":"masters"}]},
  {"id":"industry_preference","question":"Which industry excites you most?","options":[
    {"icon":"🚀","label":"Tech & Innovation","sub":"AI, cloud, blockchain, startups","value":"tech_innovation"},
    {"icon":"🏦","label":"Finance & Banking","sub":"Investment, insurance, trading","value":"finance"},
    {"icon":"🏭","label":"Manufacturing & Engineering","sub":"Construction, production, design","value":"manufacturing"},
    {"icon":"🎯","label":"Retail & Service","sub":"Sales, hospitality, customer service","value":"service"}]},
  {"id":"work_commitment","question":"How much time can you commit to career development?","options":[
    {"icon":"🌿","label":"Standard Hours (40 hrs)","sub":"Regular 9-5 work schedule","value":"standard"},
    {"icon":"💼","label":"Extra Hours (40-50 hrs)","sub":"Willing to go extra mile","value":"extra"},
    {"icon":"🔥","label":"High Commitment (50+ hrs)","sub":"Career-focused intensity","value":"high"},
    {"icon":"🎯","label":"Flexible Schedule","sub":"Role-dependent commitment","value":"flexible"}]},
]

@quiz_bp.route("/questions", methods=["GET"])
def get_questions():
    return jsonify({"questions": QUESTIONS, "total": len(QUESTIONS)})

@quiz_bp.route("/submit", methods=["POST"])
@jwt_required(optional=True)
def submit_quiz():
    uid = get_jwt_identity()
    d = request.get_json()
    answers = d.get("answers", {})
    user_skills = d.get("user_skills", [])

    if len(answers) < 5:
        return jsonify({"error":"Please answer at least 5 questions"}), 400

    careers = Career.query.all()
    matches = compute_matches(answers, careers)

    # Enrich with skill gap
    for m in matches:
        gap = compute_skill_gap(user_skills, m["career"]["skills"])
        m["skill_gap"] = gap

    top = matches[0] if matches else None

    result = QuizResult(
        user_id=int(uid) if uid else None,
        answers=json.dumps(answers),
        top_career=top["career"]["name"] if top else None,
        match_score=top["match_score"] if top else None,
        all_matches=json.dumps(matches),
        skill_gaps=json.dumps(top["skill_gap"] if top else {}),
    )
    db.session.add(result)
    db.session.commit()

    return jsonify({
        "result_id": result.id,
        "matches": matches,
        "top_career": top["career"] if top else None,
        "top_score": top["match_score"] if top else None,
    })

@quiz_bp.route("/history", methods=["GET"])
def get_history():
    results = QuizResult.query.order_by(QuizResult.created_at.desc()).limit(50).all()
    return jsonify({"results": [r.to_dict() for r in results]})

@quiz_bp.route("/result/<int:rid>", methods=["GET"])
def get_result(rid):
    r = QuizResult.query.get_or_404(rid)
    return jsonify(r.to_dict())
