from flask import Flask, request, jsonify

app = Flask(__name__)

ratings = []
users = set()

@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.json
    user = data["user"]
    true_score = data["actual_score"]
    pred_score = data["estimated_score"]
    users.add(user)
    ratings.append((true_score, pred_score))
    return jsonify({"msg": "ok"})

@app.route("/metrics")
def metrics():
    if not ratings:
        rmse = 0
    else:
        rmse = (sum((a-b)**2 for a,b in ratings) / len(ratings))**0.5

    result = f"""feedback_rmse {rmse}
feedback_unique_users {len(users)}
"""
    return result, 200, {"Content-Type": "text/plain; charset=utf-8"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
