from abc import ABC, abstractmethod
from datetime import datetime
import json


class Horodatable:
    def horodatage(self) -> str:
        ts = f"[LOG] Action à {datetime.now()}"
        print(ts)
        return ts


class Validable(ABC):
    @abstractmethod
    def valider(self):
        pass


class Serializable:
    def to_json(self) -> str:
        # On exclut l'historique interne si présent pour garder un JSON propre
        donnees = {k: v for k, v in self.__dict__.items() if k != "_historique"}
        return json.dumps(donnees, ensure_ascii=False, indent=2)


class Historisable:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._historique = []

    def enregistrer_action(self, action: str):
        self._historique.append(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {action}")

    def afficher_historique(self):
        print("--- Historique des actions ---")
        for entree in self._historique:
            print(f"  • {entree}")


class Document(Horodatable, Validable, Serializable, Historisable):
    def __init__(self, titre: str, contenu: str):
        super().__init__()
        self.titre = titre
        self.contenu = contenu
        self.enregistrer_action("Création du document")

    def valider(self):
        if not getattr(self, "titre", None) or not self.titre.strip():
            raise ValueError("Titre manquant")
        print("Validation OK")

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.enregistrer_action(f"Sauvegarde de '{self.titre}'")
        print(f"Document '{self.titre}' sauvegardé.")


if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()
    print("\nExport JSON :")
    print(doc.to_json())
    print()
    doc.afficher_historique()