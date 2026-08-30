from flask import Flask, jsonify

app = Flask(__name__)

# In-memory storage
votes = {}

# Task 1 Endpoints
@app.route("/")
def home():
    return "Welcome to the App"

@app.route("/health")
def health():
    return "App is running"

# Task 3 Endpoints
@app.route("/vote/<name>")
def vote(name):
    if name in votes:
        votes[name] += 1
    else:
        votes[name] = 1

    return jsonify({
        "message": f"Vote recorded for {name}",
        "total_votes": votes[name]
    })

@app.route("/results")
def results():
    return jsonify(votes)

# Task 4 Endpoint
@app.route("/reset")
def reset():
    votes.clear()

    return jsonify({
        "message": "All votes have been reset"
    })

if __name__ == "__main__":
    app.run(debug=True)
