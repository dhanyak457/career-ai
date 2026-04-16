from flask import Blueprint, request, jsonify
from models import Mentor

mentor_bp = Blueprint("mentors", __name__)

@mentor_bp.route("/", methods=["GET"])
def get_mentors():
    field = request.args.get("field","")
    q = Mentor.query
    if field: q = q.filter(Mentor.career_field.ilike(f"%{field}%"))
    mentors = q.all()
    return jsonify({"mentors":[m.to_dict() for m in mentors],"total":len(mentors)})

@mentor_bp.route("/<int:mid>", methods=["GET"])
def get_mentor(mid):
    m = Mentor.query.get_or_404(mid)
    return jsonify(m.to_dict())
