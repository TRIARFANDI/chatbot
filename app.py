from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# load dataset
with open("data.json") as f:
    data = json.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/profil")
def profil():
    return render_template("profil.html")

@app.route("/layanan")
def layanan():
    return render_template("layanan.html")

@app.route("/kontak")
def kontak():
    return render_template("kontak.html")

@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    user_message = request.json["message"].lower()

    response = "Maaf, saya belum mengerti pertanyaan Anda."

    for item in data:
        for pattern in item["patterns"]:
            if pattern in user_message:
                response = item["response"]
                break

    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)