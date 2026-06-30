from flask import Blueprint, jsonify

utenti_bp = Blueprint("utenti", __name__)

utenti = [
    {"id": 1, "nome": "Marco"},
    {"id": 2, "nome": "Giulia"},
    {"id": 3, "nome": "Luca"}
]


@utenti_bp.route("/utenti")
def get_utenti():
    return jsonify(utenti)


@utenti_bp.route("/utenti/<string:utente_id>")
def get_utente(utente_id):
    utente = next((u for u in utenti if u["nome"] == utente_id), None)
    if utente is None:
        return jsonify({"errore": "Utente non trovato"}), 404
    return jsonify(utente)