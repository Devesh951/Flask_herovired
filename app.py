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

