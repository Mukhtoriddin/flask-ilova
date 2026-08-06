from flask import Flask

app = Flask(__name__)

@app.route("/")
def bosh_sahifa():
    return "<h1>Salom! Bu mening Flask ilovam Docker ichida ishlayapti</h1>"

@app.route("/salom/<ism>")
def salom(ism):
    return f"<h2>Assalomu alaykum, {ism}!</h2>"


from datetime import datetime

@app.route("/vaqt")
def vaqt():
    hozir = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"<h2>Hozirgi vaqt: {hozir}</h2>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)