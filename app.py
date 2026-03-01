from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

counter = 0

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/home")
def home_redirect():
    return render_template("home.html")

@app.route("/api/message")
def message():
    return jsonify({"message": "Hello from Flask Backend 🚀"})

@app.route("/api/increment", methods=["POST"])
def increment():
    global counter
    counter += 1
    return jsonify({"counter": counter})

@app.route("/api/submit", methods=["POST"])
def submit():
    data = request.json
    name = data.get("name")
    return jsonify({"response": f"Hello {name}, your data was received!"})

if __name__ == "__main__":
    app.run(debug=True)