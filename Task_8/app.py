from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

# Free Joke API URL
JOKE_API = "https://official-joke-api.appspot.com/random_joke"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/joke")
def get_jk():
    try:
        res = requests.get(JOKE_API, timeout=5)
        res.raise_for_status()
        data = res.json()

        jk_txt = f"{data.get('setup', '')} ... {data.get('punchline', '')}"
        typ = data.get("type", "general")

        return jsonify({"st": "ok", "jk": jk_txt, "typ": typ})
    except Exception as err:
        return jsonify({"st": "err", "msg": f"Kuch glat hua: {str(err)}"}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
