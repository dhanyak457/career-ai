from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models import SkillProgress
from datetime import datetime

skill_bp = Blueprint("skills", __name__)

@skill_bp.route("/", methods=["GET"])
def get_skills():
    user_id = request.args.get("user_id")
    if not user_id: return jsonify({"skills":[]})
    skills = SkillProgress.query.filter_by(user_id=int(user_id)).all()
    return jsonify({"skills":[s.to_dict() for s in skills]})

@skill_bp.route("/", methods=["POST"])
def upsert_skill():
    d = request.get_json()
    user_id = d.get("user_id")
    if not user_id: return jsonify({"error":"user_id required"}), 400
    existing = SkillProgress.query.filter_by(user_id=user_id, skill_name=d["skill_name"]).first()
    if existing:
        existing.level = d.get("level", existing.level)
        existing.target_career = d.get("target_career", existing.target_career)
        existing.updated_at = datetime.utcnow()
        db.session.commit()
        return jsonify({"skill": existing.to_dict()})
    sp = SkillProgress(user_id=user_id, skill_name=d["skill_name"],
                       level=d.get("level",0), target_career=d.get("target_career",""))
    db.session.add(sp)
    db.session.commit()
    return jsonify({"skill": sp.to_dict()}), 201
