from flask import Flask, render_template

app = Flask(__name__)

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

if __name__ == "__main__":
    print("SERVER JALAN...")
    app.run(debug=True)