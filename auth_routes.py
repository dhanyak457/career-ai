from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from database import db
from models import User
import json

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    d = request.get_json()
    name = d.get("name","").strip()
    email = d.get("email","").strip().lower()
    password = d.get("password","")
    if not name or not email:
        return jsonify({"error":"Name and email required"}), 400
    existing = User.query.filter_by(email=email).first()
    if existing:
        token = create_access_token(identity=str(existing.id))
        return jsonify({"token":token,"user":existing.to_dict(),"message":"Logged in"}), 200
    user = User(name=name, email=email,
                education=d.get("education",""),
                current_skills=json.dumps(d.get("skills",[])),
                interests=json.dumps(d.get("interests",[])))
    if password: user.set_password(password)
    db.session.add(user)
    db.session.commit()
    token = create_access_token(identity=str(user.id))
    return jsonify({"token":token,"user":user.to_dict()}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    d = request.get_json()
    email = d.get("email","").strip().lower()
    password = d.get("password","")
    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({"error":"User not found"}), 404
    token = create_access_token(identity=str(user.id))
    return jsonify({"token":token,"user":user.to_dict()})

@auth_bp.route("/me", methods=["GET"])
@jwt_required(optional=True)
def me():
    uid = get_jwt_identity()
    if not uid: return jsonify({"user":None})
    user = User.query.get(int(uid))
    return jsonify({"user": user.to_dict() if user else None})

@auth_bp.route("/profile", methods=["PUT"])
@jwt_required(optional=True)
def update_profile():
    uid = get_jwt_identity()
    d = request.get_json()
    user = User.query.get(int(uid)) if uid else None
    if not user: return jsonify({"error":"Not found"}), 404
    if "name" in d: user.name = d["name"]
    if "education" in d: user.education = d["education"]
    if "skills" in d: user.current_skills = json.dumps(d["skills"])
    if "interests" in d: user.interests = json.dumps(d["interests"])
    db.session.commit()
    return jsonify({"user": user.to_dict()})
