import json
from pathlib import Path

FICHIER_DEMANDES = Path(__file__).with_name("demandes.json")


def charger_demandes():
    """Charge les demandes enregistrées dans le fichier JSON."""
    if not FICHIER_DEMANDES.exists():
        sauvegarder_demandes([])
        return []

    try:
        with open(FICHIER_DEMANDES, "r", encoding="utf-8") as fichier:
            contenu = json.load(fichier)

        if isinstance(contenu, list):
            return contenu

    except (json.JSONDecodeError, OSError):
        pass

    print("\nLe fichier demandes.json est illisible. Une liste vide est utilisée.")
    return []


def sauvegarder_demandes(demandes):
    """Enregistre toutes les demandes dans le fichier JSON."""
    with open(FICHIER_DEMANDES, "w", encoding="utf-8") as fichier:
        json.dump(demandes, fichier, ensure_ascii=False, indent=4)


def demander_oui_non(question, valeur_actuelle=None):
    """Demande une réponse oui/non et refuse les autres réponses."""
    while True:
        if valeur_actuelle is None:
            reponse = input(f"{question} (oui/non) : ").strip().lower()
        else:
            reponse = input(
                f"{question} (oui/non) [{valeur_actuelle}] : "
            ).strip().lower()

            if reponse == "":
                return valeur_actuelle

        if reponse in ("oui", "non"):
            return reponse

        print("Réponse invalide. Écris seulement oui ou non.")


def afficher_resume(demande, numero=None):
    debut = f"{numero} - " if numero is not None else ""
    print(
        debut
        + demande["prenom"]
        + " "
        + demande["nom"]
        + " | "
        + demande["vehicule"]["marque"]
        + " "
        + demande["vehicule"]["modele"]
        + " | "
        + demande["statut"]
    )


def afficher_fiche(demande):
    print("\n===== FICHE CLIENT =====")
    print("Client :", demande["prenom"], demande["nom"])
    print("Téléphone :", demande["telephone"])
    print("Email :", demande["email"])

    print(
        "\nVéhicule :",
        demande["vehicule"]["marque"],
        demande["vehicule"]["modele"]
    )
    print("Année :", demande["vehicule"]["annee"])
    print("Immatriculation :", demande["vehicule"]["immatriculation"])
    print("Kilométrage :", demande["vehicule"]["kilometrage"], "km")

    print("\nProblème :", demande["probleme"]["description"])
    print("Voiture roulante :", demande["probleme"]["voiture_roulante"])
    print("Voyant allumé :", demande["probleme"]["voyant_allume"])
    print("Statut :", demande["statut"])


def nouvelle_demande(demandes):
    print("\n----- NOUVELLE DEMANDE -----")

    prenom = input("Prénom du client : ").strip()
    nom = input("Nom du client : ").strip()
    telephone = input("Téléphone : ").strip()
    email = input("Email : ").strip()

    marque = input("Marque du véhicule : ").strip()
    modele = input("Modèle du véhicule : ").strip()
    annee = input("Année du véhicule : ").strip()
    immatriculation = input("Immatriculation : ").strip().upper()
    kilometrage = input("Kilométrage : ").strip()

    description = input("Description du problème : ").strip()
    voiture_roule = demander_oui_non("La voiture peut-elle rouler ?")
    voyant = demander_oui_non("Un voyant est-il allumé ?")

    demande = {
        "prenom": prenom,
        "nom": nom,
        "telephone": telephone,
        "email": email,
        "vehicule": {
            "marque": marque,
            "modele": modele,
            "annee": annee,
            "immatriculation": immatriculation,
            "kilometrage": kilometrage
        },
        "probleme": {
            "description": description,
            "voiture_roulante": voiture_roule,
            "voyant_allume": voyant
        },
        "statut": "nouvelle"
    }

    demandes.append(demande)
    sauvegarder_demandes(demandes)

    print("\nDemande enregistrée avec succès.")
    afficher_fiche(demande)


def modifier_texte(question, valeur_actuelle):
    nouvelle_valeur = input(f"{question} [{valeur_actuelle}] : ").strip()
    if nouvelle_valeur == "":
        return valeur_actuelle
    return nouvelle_valeur


def modifier_demande(demande, demandes):
    print("\n----- MODIFIER LA DEMANDE -----")
    print("Appuie sur Entrée pour conserver la valeur actuelle.\n")

    demande["prenom"] = modifier_texte("Prénom", demande["prenom"])
    demande["nom"] = modifier_texte("Nom", demande["nom"])
    demande["telephone"] = modifier_texte("Téléphone", demande["telephone"])
    demande["email"] = modifier_texte("Email", demande["email"])

    vehicule = demande["vehicule"]
    vehicule["marque"] = modifier_texte("Marque", vehicule["marque"])
    vehicule["modele"] = modifier_texte("Modèle", vehicule["modele"])
    vehicule["annee"] = modifier_texte("Année", vehicule["annee"])
    vehicule["immatriculation"] = modifier_texte(
        "Immatriculation", vehicule["immatriculation"]
    ).upper()
    vehicule["kilometrage"] = modifier_texte(
        "Kilométrage", vehicule["kilometrage"]
    )

    probleme = demande["probleme"]
    probleme["description"] = modifier_texte(
        "Description du problème", probleme["description"]
    )
    probleme["voiture_roulante"] = demander_oui_non(
        "La voiture peut-elle rouler ?",
        probleme["voiture_roulante"]
    )
    probleme["voyant_allume"] = demander_oui_non(
        "Un voyant est-il allumé ?",
        probleme["voyant_allume"]
    )

    sauvegarder_demandes(demandes)
    print("\nDemande modifiée avec succès.")


def menu_fiche(demandes, index):
    while True:
        demande = demandes[index]
        afficher_fiche(demande)

        print("\n1 - Changer le statut")
        print("2 - Modifier la demande")
        print("3 - Supprimer la demande")
        print("4 - Retour")

        action = input("\nVotre choix : ").strip()

        if action == "1":
            if demande["statut"] == "traitée":
                demande["statut"] = "nouvelle"
                print("\nLa demande est de nouveau marquée comme nouvelle.")
            else:
                demande["statut"] = "traitée"
                print("\nLa demande a été marquée comme traitée.")

            sauvegarder_demandes(demandes)

        elif action == "2":
            modifier_demande(demande, demandes)

        elif action == "3":
            confirmation = input(
                "\nConfirmer la suppression ? (oui/non) : "
            ).strip().lower()

            if confirmation == "oui":
                demandes.pop(index)
                sauvegarder_demandes(demandes)
                print("\nDemande supprimée.")
                return

            print("\nSuppression annulée.")

        elif action == "4":
            return

        else:
            print("\nChoix invalide.")


def choisir_demande(demandes, indices=None):
    if indices is None:
        indices = list(range(len(demandes)))

    if len(indices) == 0:
        print("\nAucune demande trouvée.")
        return

    print("\n===== LISTE DES DEMANDES =====")
    for position, index_reel in enumerate(indices, start=1):
        afficher_resume(demandes[index_reel], position)

    while True:
        numero = input(
            "\nNuméro à consulter (ou 0 pour revenir) : "
        ).strip()

        if not numero.isdigit():
            print("Entre un nombre valide.")
            continue

        numero = int(numero)

        if numero == 0:
            return

        if 1 <= numero <= len(indices):
            menu_fiche(demandes, indices[numero - 1])
            return

        print("Ce numéro n'existe pas.")


def voir_demandes(demandes):
    if len(demandes) == 0:
        print("\nAucune demande enregistrée.")
        return

    choisir_demande(demandes)


def rechercher_demande(demandes):
    if len(demandes) == 0:
        print("\nAucune demande enregistrée.")
        return

    recherche = input(
        "\nNom, téléphone, immatriculation, marque ou modèle : "
    ).strip().lower()

    if recherche == "":
        print("\nLa recherche ne peut pas être vide.")
        return

    resultats = []

    for index, demande in enumerate(demandes):
        texte_recherche = " ".join([
            demande["prenom"],
            demande["nom"],
            demande["telephone"],
            demande["email"],
            demande["vehicule"]["marque"],
            demande["vehicule"]["modele"],
            demande["vehicule"]["immatriculation"]
        ]).lower()

        if recherche in texte_recherche:
            resultats.append(index)

    if len(resultats) == 0:
        print("\nAucun résultat trouvé.")
        return

    print(f"\n{len(resultats)} résultat(s) trouvé(s).")
    choisir_demande(demandes, resultats)


def afficher_menu_principal():
    print("\n================================")
    print("           GARAGEAI")
    print("================================")
    print("1 - Nouvelle demande")
    print("2 - Voir les demandes")
    print("3 - Rechercher une demande")
    print("4 - Quitter")


def main():
    demandes = charger_demandes()

    while True:
        afficher_menu_principal()
        choix = input("\nVotre choix : ").strip()

        if choix == "1":
            nouvelle_demande(demandes)

        elif choix == "2":
            voir_demandes(demandes)

        elif choix == "3":
            rechercher_demande(demandes)

        elif choix == "4":
            print("\nAu revoir !")
            break

        else:
            print("\nChoix invalide.")


if __name__ == "__main__":
    main()