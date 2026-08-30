from flask import Flask  # Fixed: Syntax must be "from package import module"

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Jenkins + Docker + Kubernetes!"

@app.route("/health")
def health():
    return "OK", 200  # Explicitly returning a 200 OK status code is best practice for health checks

@app.route("/about")
def about():
    return "This is a simple Flask app deployed with Jenkins, Docker, and Kubernetes! Made By Anfal Qureshi"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
