from flask import Blueprint, request, jsonify
from logic.other_year_logic import analyze_other_year

other_year_bp = Blueprint("other_year", __name__)

@other_year_bp.route("/career", methods=["POST"])
def other_year_flow():
    data = request.json
    result = analyze_other_year(data)
    return jsonify(result)
