# app/routes.py

from flask import request, jsonify, redirect, abort
from app.models import url_store
from app.utils import is_valid_url, generate_code

BASE_URL = "http://localhost:5000"

def register_url_routes(app):
    @app.route("/api/shorten", methods=["POST"])
    def shorten_url():
        data = request.get_json()
        if not data or "url" not in data:
            return jsonify({"error": "Missing 'url' in request"}), 400

        url = data["url"]
        if not is_valid_url(url):
            return jsonify({"error": "Invalid URL format"}), 400

        code = generate_code()
        while url_store.get(code):
            code = generate_code()

        url_store.add(code, url)
        return jsonify({
            "short_code": code,
            "short_url": f"{BASE_URL}/{code}"
        }), 201

    @app.route("/<code>", methods=["GET"])
    def redirect_url(code):
        entry = url_store.get(code)
        if not entry:
            abort(404)
        url_store.increment_clicks(code)
        return redirect(entry["url"], code=302)

    @app.route("/api/stats/<code>", methods=["GET"])
    def get_stats(code):
        entry = url_store.get_stats(code)
        if not entry:
            abort(404)
        return jsonify({
            "url": entry["url"],
            "clicks": entry["clicks"],
            "created_at": entry["created_at"].isoformat()
        })
