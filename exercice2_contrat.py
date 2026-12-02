import json
import csv
import io
from datetime import datetime


class Horodatable:
    def timestamp(self) -> str:
        return datetime.now().isoformat(timespec="seconds")


class Serializable:
    def to_json(self) -> str:
        donnees = {k: v for k, v in self.__dict__.items() if k != "historique"}
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str: str):
        return cls(**json.loads(json_str))


class ExportableMixin:
    def to_csv(self) -> str:
        donnees = {k: v for k, v in self.__dict__.items() if k != "historique"}
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=donnees.keys(), delimiter=";")
        writer.writeheader()
        writer.writerow(donnees)
        return output.getvalue().strip()

    def to_xml(self) -> str:
        nom_racine = self.__class__.__name__.lower()
        balises = [
            f"  <{k}>{v}</{k}>"
            for k, v in self.__dict__.items()
            if k != "historique"
        ]
        return f"<{nom_racine}>\n" + "\n".join(balises) + f"\n</{nom_racine}>"


class Historisable:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.historique = []

    def enregistrer_etat(self):
        etat = {k: v for k, v in self.__dict__.items() if k != "historique"}
        self.historique.append((datetime.now(), etat.copy()))


class Journalisable:
    def journaliser(self, message: str):
        print(f"[Journal] {datetime.now()}: {message}")


class Contrat(Serializable, ExportableMixin, Historisable, Journalisable, Horodatable):
    def __init__(self, id: int, description: str):
        super().__init__()
        self.id = id
        self.description = description
        self.derniere_maj = self.timestamp()

    def modifier(self, nouvelle_desc: str):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc
        self.derniere_maj = self.timestamp()


class Commande(Serializable, ExportableMixin, Historisable, Journalisable, Horodatable):
    def __init__(self, numero: str, montant: float, statut: str = "En attente"):
        super().__init__()
        self.numero = numero
        self.montant = montant
        self.statut = statut

    def changer_statut(self, nouveau_statut: str):
        self.journaliser(f"Commande {self.numero} -> {nouveau_statut}")
        self.enregistrer_etat()
        self.statut = nouveau_statut


if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print("JSON :", c.to_json())
    print("\nCSV :\n" + c.to_csv())
    print("\nXML :\n" + c.to_xml())

    print("\n--- Test sur Commande ---")
    cmd = Commande("CMD-2026", 450.0)
    cmd.changer_statut("Expédiée")
    print(cmd.to_json())