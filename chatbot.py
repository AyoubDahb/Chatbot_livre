import csv


# permet de charger le dictio
def charger_donnees():
    with open("dictio.csv", newline='', encoding="utf-8") as f:
        return {
            row["titre"].strip().lower(): {k.strip().lower(): v.strip() for k, v in row.items()}
            for row in csv.DictReader(f, skipinitialspace=True)
        }

# fonction permettant de trouver les mots clées 
def trouver_info(question, data):
    question_petit = question.lower()
    
    # Détection des mots-clés pour chaque catégorie
    mots_categorie = {
        "auteur": ["auteur", "écrit", "écrite", "écrire", "qui a écrit", "qui a ecrit"],
        "domaine": ["domaine", "genre", "type"],
        "annee": ["année", "annee", "sorti", "publication"],
        "disponibilite": ["dispo", "disponible", "est disponible", "disponibilité"]
    }

    for titre in data:
        if titre in question_petit:  # le titre est mentionné
            for cat, mots in mots_categorie.items():
                if any(mot in question_petit for mot in mots):
                    valeur = data[titre][cat]
                    # on transforme "oui" et "non" en "est disponible" ou "n'est pas disponible"
                    if cat == "disponibilite":
                        if valeur.lower() == "oui":
                            return f"{titre} est disponible "
                        else:
                            return f"{titre} n'est pas disponible "
                    else:
                        return f"{cat} de {titre} : {valeur}"
            return "Catégorie non reconnue."
    return "Titre non trouvé."


# Programme principal
donnees = charger_donnees()
print("Bienvenue ! Posez vos questions sur les livres (tapez 'stop' pour arrêter).")

while True:
    question = input("\nVotre question : ").strip()
    if question.lower() == "stop":
        break
    print(trouver_info(question, donnees))





# while rep != "quitter":
#     user_input = input("Taper votre question : ")

#     if user_input in dictio:
#         rep = dictio[user_input]
#     elif user_input == "stop":
#         rep = "quitter"
#         print("Programme terminé.")
#         break
#     else:
#         rep = "Je n'ai pas compris, veuillez réessayer."

    # print(rep)
