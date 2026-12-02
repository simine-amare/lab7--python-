import copy
import datetime


class ValidationMixin:
    """Vérifie que le titre de la tâche est toujours renseigné et non vide."""
    def valider_titre(self):
        titre = getattr(self, "titre", None)
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Erreur de validation : le titre de la tâche est obligatoire et ne peut pas être vide.")


class HistoriqueMixin:
    """Enregistre chaque version antérieure de la description avant modification."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._historique_versions = []

    def sauvegarder_version(self):
        snapshot = {
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "description": copy.deepcopy(getattr(self, "description", ""))
        }
        self._historique_versions.append(snapshot)

    def afficher_historique(self):
        print(f"=== Historique des versions pour '{self.titre}' ===")
        if not self._historique_versions:
            print("  Aucune modification enregistrée.")
            return
        for idx, version in enumerate(self._historique_versions, start=1):
            print(f"  Version {idx} [{version['date']}] : {version['description']}")


class JournalisationMixin:
    """Affiche dans la console une trace horodatée des actions effectuées."""
    def journaliser(self, action: str):
        horodatage = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        print(f"[JOURNAL {horodatage}] {action}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre: str, description: str):
        super().__init__()
        self.titre = titre
        self.valider_titre()
        self.description = description
        self.date_creation = datetime.datetime.now()
        self.journaliser(f"Création de la tâche '{self.titre}' (créée le {self.date_creation.strftime('%Y-%m-%d %H:%M:%S')}).")

    def mettre_a_jour(self, nouvelle_description: str):
        self.valider_titre()
        self.sauvegarder_version()
        self.description = nouvelle_description
        self.journaliser(f"Mise à jour de la description de la tâche '{self.titre}'.")

    def __str__(self) -> str:
        return f"Tâche : {self.titre} | Description actuelle : {self.description}"


if __name__ == "__main__":
    # 1. Création d'une tâche valide
    tache = Tache("Préparer le TP7", "Rédiger les exercices 1 et 2 sur les Mixins.")
    print(tache)

    # 2. Mises à jour successives
    tache.mettre_a_jour("Rédiger les exercices 1, 2 et 3 sur les Mixins.")
    tache.mettre_a_jour("Finaliser le code, tester et pousser sur GitHub.")

    print("\nÉtat actuel :", tache)
    print()

    # 3. Consultation de l'historique des anciennes descriptions
    tache.afficher_historique()

    # 4. Vérification de la validation automatique sur un titre vide
    print("\nTest de validation avec titre vide :")
    try:
        tache_invalide = Tache("   ", "Description sans titre")
    except ValueError as e:
        print(e)