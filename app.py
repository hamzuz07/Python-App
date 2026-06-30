from flask import Flask
from routes.utenti import utenti_bp

app = Flask(__name__)

# Registriamo le route definite in routes/utenti.py
app.register_blueprint(utenti_bp)


@app.route("/")
def home():
    return "Benvenuto nella mia prima API!"


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
    
