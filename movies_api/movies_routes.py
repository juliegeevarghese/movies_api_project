from flask import Blueprint, jsonify

movies_bp = Blueprint("movies", __name__, url_prefix="/movies")

@movies_bp.get("/health")
def health():
    return jsonify({"status": "ok"})