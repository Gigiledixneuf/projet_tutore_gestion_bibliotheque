# Gestion d'une bibliothèque

# Initialisation de la bibliothèque
livres = []

# Fonction pour ajouter un livre
def ajouter_livre():

    titre = input("Entrer le titre du livre : ")
    auteur = input("Entrer le nom de l'auteur : ")

    livre = {
        "titre": titre,
        "auteur": auteur
    }

    livres.append(livre)

    print("Livre ajouté avec succès !")


# Fonction pour afficher les livres
def afficher_livres():

    if len(livres) == 0:
        print("Aucun livre enregistré.")

    else:
        print("\nListe des livres :")

        for livre in livres:
            print("----------------------")
            print("Titre :", livre["titre"])
            print("Auteur :", livre["auteur"])


# Fonction pour rechercher un livre
def rechercher_livre():

    recherche = input("Entrer le titre du livre à rechercher : ")

    trouve = False

    for livre in livres:

        if recherche.lower() in livre["titre"].lower():

            print("\nLivre trouvé")
            print("Titre :", livre["titre"])
            print("Auteur :", livre["auteur"])

            trouve = True

    if trouve == False:
        print("Livre introuvable.")


# Programme principal
while True:

    print("\n===== BIBLIOTHÈQUE =====")
    print("1. Ajouter un livre")
    print("2. Afficher les livres")
    print("3. Rechercher un livre")
    print("4. Quitter")

    choix = input("Entrer votre choix : ")

    if choix == "1":
        ajouter_livre()

    elif choix == "2":
        afficher_livres()

    elif choix == "3":
        rechercher_livre()

    elif choix == "4":
        print("Fin du programme.")
        break

    else:
        print("Choix invalide.")
