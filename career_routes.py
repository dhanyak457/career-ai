from flask import Blueprint, request, jsonify
from database import db
from models import Career
import json

career_bp = Blueprint("careers", __name__)

@career_bp.route("/", methods=["GET"])
def get_all():
    category = request.args.get("category","")
    q = Career.query
    if category: q = q.filter_by(category=category)
    careers = q.all()
    return jsonify({"careers":[c.to_dict() for c in careers],"total":len(careers)})

@career_bp.route("/<int:cid>", methods=["GET"])
def get_one(cid):
    c = Career.query.get_or_404(cid)
    return jsonify(c.to_dict())

@career_bp.route("/search", methods=["GET"])
def search():
    q = request.args.get("q","").lower()
    if not q: return jsonify({"careers":[]})
    careers = Career.query.filter(
        Career.name.ilike(f"%{q}%") | Career.description.ilike(f"%{q}%") | Career.category.ilike(f"%{q}%")
    ).all()
    return jsonify({"careers":[c.to_dict() for c in careers]})

@career_bp.route("/categories", methods=["GET"])
def categories():
    rows = db.session.query(Career.category).distinct().all()
    return jsonify({"categories":[r[0] for r in rows if r[0]]})
