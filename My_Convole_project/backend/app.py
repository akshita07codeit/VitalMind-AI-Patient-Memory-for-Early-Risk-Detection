from flask import Flask, request, jsonify
from qdrant_service import search_patient_memory, generate_recommendation
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/search", methods=["POST"])
def search():
    data = request.json
    patient_id = data["patient_id"]
    query = data["query"]

    evidence, total_risk = search_patient_memory(patient_id, query)
    recommendation = generate_recommendation(total_risk)

    return jsonify({
        "total_risk": total_risk,
        "recommendation": recommendation,
        "evidence": evidence
    })

if __name__ == "__main__":
    app.run(debug=True)
