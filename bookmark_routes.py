from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models import Bookmark

bookmark_bp = Blueprint("bookmarks", __name__)

@bookmark_bp.route("/", methods=["GET"])
@jwt_required(optional=True)
def get_bookmarks():
    uid = get_jwt_identity()
    user_id = request.args.get("user_id", uid)
    if not user_id: return jsonify({"bookmarks":[]})
    bks = Bookmark.query.filter_by(user_id=int(user_id)).all()
    return jsonify({"bookmarks":[b.to_dict() for b in bks]})

@bookmark_bp.route("/", methods=["POST"])
@jwt_required(optional=True)
def add_bookmark():
    uid = get_jwt_identity()
    d = request.get_json()
    user_id = d.get("user_id") or (int(uid) if uid else None)
    if not user_id: return jsonify({"error":"user_id required"}), 400
    existing = Bookmark.query.filter_by(user_id=user_id, career_id=d["career_id"]).first()
    if existing: return jsonify({"bookmark":existing.to_dict(),"message":"Already saved"}), 200
    bk = Bookmark(user_id=user_id, career_id=d["career_id"], notes=d.get("notes",""))
    db.session.add(bk)
    db.session.commit()
    return jsonify({"bookmark":bk.to_dict()}), 201

@bookmark_bp.route("/<int:bid>", methods=["DELETE"])
def delete_bookmark(bid):
    bk = Bookmark.query.get_or_404(bid)
    db.session.delete(bk)
    db.session.commit()
    return jsonify({"message":"Removed"})
