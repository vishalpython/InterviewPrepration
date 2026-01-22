# Example GenAI endpoint (placeholder)
from flask import Blueprint, request, jsonify
bp = Blueprint('genai', __name__)

@bp.route('/summarize', methods=['POST'])
def summarize():
    data = request.json or {}
    text = data.get('text', '')
    # placeholder response
    return jsonify({"summary": text[:140]})
