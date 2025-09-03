from flask import Flask, render_template, request
import csv
import os

app = Flask(__name__)

# Vérifie si le fichier existe déjà, sinon crée avec en-têtes
if not os.path.exists("entries.csv"):
    with open("entries.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "First Name", "Last Name", "Email",
            "City", "Device", "Account Date", "BTC Address"
        ])

@app.route("/", methods=["GET", "POST"])
def page1():
    if request.method == "POST":
        # Récupérer les données de la page 1
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        email = request.form.get("email")
        city = request.form.get("city")
        device = request.form.get("device")
        account_date = request.form.get("account_date")

        # Sauvegarde temporaire en session-like (fichier intermédiaire)
        with open("temp_user.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([first_name, last_name, email, city, device, account_date])

        return render_template("page2.html")
    return render_template("page1.html")

@app.route("/page2", methods=["GET", "POST"])
def page2():
    if request.method == "POST":
        btc_address = request.form.get("btc_address")
        confirm_btc = request.form.get("confirm_btc")

        if btc_address != confirm_btc:
            return "BTC addresses do not match. Please go back and try again."

        # Récupérer les infos de la première page
        if os.path.exists("temp_user.csv"):
            with open("temp_user.csv", "r") as f:
                data = next(csv.reader(f))  # Lis la ligne
            os.remove("temp_user.csv")  # Supprime le fichier temporaire
        else:
            data = ["", "", "", "", "", ""]

        # Ajouter l'adresse BTC et sauvegarder dans entries.csv
        with open("entries.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(data + [btc_address])

        return "Thank you! Your entry has been successfully recorded."

    return render_template("page2.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
