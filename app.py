from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Merhaba! Uygulama calisiyor."

print("SUNUCU BASLADI")

if __name__ == "__main__":
    app.run(debug=True)
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
