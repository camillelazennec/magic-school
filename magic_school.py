from abc import ABC, abstractmethod


class EtreMagique(ABC):
    """Classe abstraite représentant un être magique.

    Attributs privés:
        __nom (str)
        __energie (int)
        __sort_favori (str)
    """

    def __init__(self, nom: str, energie: int, sort_favori: str = 'Lumos'):
        self.__nom = nom
        self.__energie = int(energie)
        self.__sort_favori = sort_favori

    # --- Accesseurs (méthodes publiques qui lisent des attributs privés)
    def quelEstTonNom(self) -> str:
        return self.__nom

    def quelleEstTonEnergie(self) -> int:
        return self.__energie

    def quelEstTonSortFavori(self) -> str:
        return self.__sort_favori

    # --- Comportements communs
    def parler(self, texte: str) -> None:
        print(f"({self.quelEstTonNom()}) - {texte}")

    def se_presenter(self) -> None:
        print(f"Bonjour, je m'appelle {self.quelEstTonNom()}. Mon sort favori est {self.quelEstTonSortFavori()} et j'ai {self.quelleEstTonEnergie()} points d'énergie.")

    def lancerSonSort(self) -> None:
        print(f"Ah ! Un puissant {self.quelEstTonSortFavori()} !")

    # Méthode utilitaire pour modifier l'énergie (protégée)
    def _modifier_energie(self, delta: int) -> None:
        self.__energie += int(delta)
        if self.__energie < 0:
            self.__energie = 0

    @abstractmethod
    def manger(self) -> None:
        """Méthode abstraite: recharge ou récupère de l'énergie d'une façon propre à la sous-classe."""
        pass


# --------------------- Sous-classes ---------------------

class Eleve(EtreMagique):
    def __init__(self, nom: str, niveau_etude: int = 1, energie: int = 50, sort_favori: str = 'Lumos'):
        super().__init__(nom, energie, sort_favori)
        self.niveau_etude = niveau_etude
        self.sorts_connus = {sort_favori}

    # Surcharge de quelEstTonNom
    def quelEstTonNom(self) -> str:
        return f"l'élève {super().quelEstTonNom()}"

    # Enrichissement de la présentation via super()
    def se_presenter(self) -> None:
        super().se_presenter()
        print(f"Je suis au niveau d'étude {self.niveau_etude}.")

    def apprendre_un_sort(self, nouveau_sort: str) -> None:
        self.sorts_connus.add(nouveau_sort)
        print(f"{self.quelEstTonNom()} a appris le sort '{nouveau_sort}'.")

    def lancerSonSort(self) -> None:
        # On consomme de l'énergie en lançant un sort
        sort = self.quelEstTonSortFavori()
        print(f"{self.quelEstTonNom()} lance {sort} !")
        self._modifier_energie(-10)
        print(f"Énergie restante: {self.quelleEstTonEnergie()}")

    def manger(self) -> None:
        print(f"{self.quelEstTonNom()} mange à la cantine pour récupérer de l'énergie.")
        self._modifier_energie(+20)
        print(f"Énergie après repas: {self.quelleEstTonEnergie()}")


class Professeur(EtreMagique):
    def __init__(self, nom: str, nb_eleves_formes: int = 0, energie: int = 100, sort_favori: str = 'Lumos'):
        super().__init__(nom, energie, sort_favori)
        self.nb_eleves_formes = int(nb_eleves_formes)

    def quelEstTonNom(self) -> str:
        return f"Professeur {super().quelEstTonNom()}"

    def se_presenter(self) -> None:
        super().se_presenter()
        print(f"Nombre d'élèves formés : {self.nb_eleves_formes}.")

    def enseigner(self, sort: str, eleve: Eleve) -> None:
        if not isinstance(eleve, Eleve):
            raise TypeError("Un professeur ne peut enseigner qu'à un Eleve.")
        eleve.apprendre_un_sort(sort)
        self.nb_eleves_formes += 1
        print(f"{self.quelEstTonNom()} a enseigné '{sort}' à {eleve.quelEstTonNom()}.")

    def manger(self) -> None:
        print(f"{self.quelEstTonNom()} mange à la table d'honneur.")
        self._modifier_energie(+30)
        print(f"Énergie après repas: {self.quelleEstTonEnergie()}")


class Creature(EtreMagique):
    def __init__(self, nom: str, type_creature: str = 'Mystique', puissance: int = 150, energie: int = 150, sort_favori: str = 'Lumos'):
        super().__init__(nom, energie, sort_favori)
        self.type_creature = type_creature
        self.puissance = int(puissance)

    def quelEstTonNom(self) -> str:
        return f"{super().quelEstTonNom()} la créature"

    def se_presenter(self) -> None:
        super().se_presenter()
        print(f"Type: {self.type_creature}, Puissance: {self.puissance}.")

    def attaquer(self, cible: EtreMagique, dommage: int = 20) -> None:
        if not isinstance(cible, EtreMagique):
            raise TypeError("La cible doit être un être magique.")
        print(f"{self.quelEstTonNom()} attaque {cible.quelEstTonNom()} et inflige {dommage} dégâts !")
        cible._modifier_energie(-dommage)

    def proteger(self, allié: EtreMagique, bonus: int = 15) -> None:
        if not isinstance(allié, EtreMagique):
            raise TypeError("L'allié doit être un être magique.")
        print(f"{self.quelEstTonNom()} protège {allié.quelEstTonNom()} et lui donne {bonus} énergie.")
        allié._modifier_energie(+bonus)

    def manger(self) -> None:
        print(f"{self.quelEstTonNom()} se nourrit d'énergie cosmique.")
        self._modifier_energie(+40)
        print(f"Énergie après repas: {self.quelleEstTonEnergie()}")


class Gardien(Creature):
    def __init__(self, nom: str, lieu: str = 'la Tour des Anciens', puissance: int = 200, energie: int = 200, sort_favori: str = 'Lumos'):
        super().__init__(nom, type_creature='Gardien', puissance=puissance, energie=energie, sort_favori=sort_favori)
        self.lieu = lieu

    # Termine toutes ses phrases par "Hummm..."
    def parler(self, texte: str) -> None:
        super().parler(texte + " Hummm...")

    def se_presenter(self) -> None:
        # On utilise le comportement de Creature mais on ajoute le lieu
        print(f"{self.quelEstTonNom()} garde {self.lieu}.")
        super().se_presenter()

    def effrayer(self, intrus: EtreMagique) -> None:
        print(f"{self.quelEstTonNom()} effraie {intrus.quelEstTonNom()} ! Hummm...")
        intrus._modifier_energie(-30)

    def manger(self) -> None:
        print(f"{self.quelEstTonNom()} médite pour recharger son énergie. Hummm...")
        self._modifier_energie(+50)
        print(f"Énergie après méditation: {self.quelleEstTonEnergie()} Hummm...")


class Directeur(Professeur):
    def __init__(self, nom: str, titre: str = 'Grand Maître', nb_eleves_formes: int = 0, energie: int = 120, sort_favori: str = 'Lumos'):
        super().__init__(nom, nb_eleves_formes=nb_eleves_formes, energie=energie, sort_favori=sort_favori)
        self.titre = titre

    def quelEstTonNom(self) -> str:
        # Toujours forcé à être appelé 'Directeur {nom}'
        return f"Directeur {super().quelEstTonNom().replace('Professeur ', '')}"

    def se_presenter(self) -> None:
        # Le Directeur ajoute son titre et réclame qu'on l'appelle correctement
        print(f"{self.quelEstTonNom()}, titre: {self.titre}.")
        print(f"Je ne supporte pas qu'on m'appelle autrement que '{self.quelEstTonNom()}'.")
        print(f"Énergie: {self.quelleEstTonEnergie()}.")

    def nommer(self, eleve: Eleve, nouveau_nom: str) -> None:
        # On change le nom privé de l'élève (hack via sa méthode publique si disponible)
        # Ici on suppose que l'élève a un attribut privé, on ne peut pas y accéder directement
        # Nous utilisons la technique suivante: on retire l'apostrophe & titre dans quelEstTonNom()
        # et on affecte via _EtreMagique__nom si nécessaire (connaissance du name-mangling)
        if not isinstance(eleve, Eleve):
            raise TypeError("On ne peut nommer que des élèves.")
        eleve._EtreMagique__nom = nouveau_nom
        print(f"{self.quelEstTonNom()} a nommé l'élève. Nouveau nom: {eleve.quelEstTonNom()}.")

    def revoquer(self, professeur: Professeur) -> None:
        if not isinstance(professeur, Professeur):
            raise TypeError("On ne peut révoquer que des professeurs.")
        professeur._EtreMagique__nom = 'Professeur révoqué'
        print(f"{self.quelEstTonNom()} a révoqué un professeur. Nouveau nom: {professeur.quelEstTonNom()}.")

    def rassembler(self, liste_etres: list) -> None:
        print(f"{self.quelEstTonNom()} rassemble tout le monde :")
        for etre in liste_etres:
            print(f" - {etre.quelEstTonNom()}")

    def manger(self) -> None:
        print(f"{self.quelEstTonNom()} mange à la table d'honneur (en tant que Directeur).")
        self._modifier_energie(+40)
        print(f"Énergie après repas: {self.quelleEstTonEnergie()}")


# --------------------- Petit scénario de test ---------------------

def scenario_demo():
    print("--- Début du scénario MagicSchool ---")

    eleve = Eleve('Alina', niveau_etude=2)
    prof = Professeur('Balthazar')
    creature = Creature('Nargul', type_creature='Dragon', puissance=180)
    gardien = Gardien('Ombre', lieu='Temple du Temps')
    directeur = Directeur('Merlin')

    # Présentations
    eleve.se_presenter()
    prof.se_presenter()
    creature.se_presenter()
    gardien.se_presenter()
    directeur.se_presenter()

    # Interactions
    prof.enseigner('Alohomora', eleve)
    eleve.lancerSonSort()
    creature.attaquer(eleve, dommage=25)
    creature.proteger(prof)
    gardien.effrayer(creature)

    # Directeur actions
    directeur.nommer(eleve, 'Alina la Brave')
    directeur.revoquer(prof)
    directeur.rassembler([eleve, prof, creature, gardien])

    # Mangeons
    eleve.manger()
    prof.manger()
    creature.manger()
    gardien.manger()
    directeur.manger()

    print("--- Fin du scénario ---")


if __name__ == '__main__':
    scenario_demo()
