from flask import Blueprint, request, jsonify
from logic.first_year_logic import analyze_first_year

first_year_bp = Blueprint("first_year", __name__)

@first_year_bp.route("/first-year", methods=["POST"])
def first_year_flow():
    data = request.json
    result = analyze_first_year(data)
    return jsonify(result)
