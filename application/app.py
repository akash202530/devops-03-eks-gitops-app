from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/")
def index():
    return "Hello from EKS and Argo CD"

@app.get("/health")
def health():
    return jsonify({"status": "healthy", "platform": "eks"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)