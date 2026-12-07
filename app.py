# TP6 PRAVAN - Python/Flask : gestion d'une liste de personnes
# [slide à confirmer] = je n'ai pas trouvé ce concept dans le cours, à vérifier

# J'importe Flask (vu dans le slide 98), render_template (slide 113)
# et request (slides 125 et 132)
# redirect sert à revenir à une autre page [slide à confirmer]
from flask import Flask, render_template, request, redirect

# J'importe le module json (slides 33 et 50)
import json

# Je crée l'application Flask (slides 99 et 101)
app = Flask(__name__)

# La liste de dictionnaires persons (slide 32)
# Chaque personne a : nom, prenom, points
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
]


# Fonction qui calcule le nombre de lignes et le total des points (fonction : slide 41)
def calculer():
    lignes = 0
    points = 0
    # Boucle for sur la liste (slide 38)
    for p in persons:
        lignes = lignes + 1
        points = points + p["points"]
    return lignes, points


# Page d'accueil : @app.route lie l'adresse "/" à la fonction (slides 105 et 106)
@app.route("/")
def index():
    lignes, points = calculer()
    # J'envoie les variables à index.html (slides 126 et 139)
    return render_template("index.html", persons=persons, lignes=lignes, points=points)


# Affiche le formulaire d'ajout
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


# Ajoute une personne : le formulaire utilise POST (slide 132)
@app.route("/addPerson", methods=["POST"])
def addPerson():
    # Je récupère les champs du formulaire avec request.form (slide 132)
    nom = request.form["nom"]
    prenom = request.form["prenom"]
    points = int(request.form["points"])   # int transforme le texte en nombre (slide 125)

    # J'ajoute un dictionnaire à la liste [slide à confirmer : append]
    persons.append({"nom": nom, "prenom": prenom, "points": points})

    # Je retourne à la page d'accueil
    return redirect("/")


# Affiche le formulaire de suppression
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")


# Supprime une personne selon son numéro
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    id = int(request.form["id"])

    # Condition if (slide 36) : on vérifie que le numéro existe
    # Les numéros commencent à 1 mais la liste commence à 0, donc id - 1
    if id >= 1 and id <= len(persons):
        persons.pop(id - 1)   # [slide à confirmer : pop]

    return redirect("/")


# Affiche les données en JSON

@app.route("/dataJson")
def dataJson():
    lignes, points = calculer()

    # json.dumps transforme les données en JSON (slide 33)
    contenu = json.dumps({
        "persons": persons,
        "lignes": lignes,
        "points": points
    })

    return render_template("dataJson.html", contenu=contenu)



# Je lance le serveur (slide 101)
if __name__ == "__main__":
    app.run(debug=True)
