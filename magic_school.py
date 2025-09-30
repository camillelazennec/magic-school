from abc import ABC, abstractmethod


class EtreMagique(ABC):
    """Classe abstraite représentant un être magique.

    Attributs privés:
        __nom (str)
        __energie (int)
        __sort_favori (str)
    """

    def __init__(self, nom: str, energie: int, sort_favori: str = 'Lumos'):
        # Les attributs sont privés (double underscore)
        self.__nom = nom
        self.__energie = int(energie)
        self.__sort_favori = sort_favori

    # --- Accesseurs (méthodes publiques qui lisent des attributs privés)
    def quelEstTonNom(self) -> str:
        # Retourne le nom (ou la façon organisée dont l'objet veut être nommé).
        return self.__nom

    def quelleEstTonEnergie(self) -> int:
        # Retourne l'énergie actuelle.
        return self.__energie

    def quelEstTonSortFavori(self) -> str:
        # Retourne le sort préféré.
        return self.__sort_favori

    # --- Comportements communs
    def parler(self, texte: str) -> None:
        # Affiche un message préfixé par le nom de l'être.
        print(f"({self.quelEstTonNom()}) - {texte}")

    def se_presenter(self) -> None:
        # Manière standard de se présenter.
        print(f"Bonjour, je m'appelle {self.quelEstTonNom()}. Mon sort favori est {self.quelEstTonSortFavori()} et j'ai {self.quelleEstTonEnergie()} points d'énergie.")

    def lancerSonSort(self) -> None:
        # Action simple pour lancer le sort favori.
        print(f"Ah ! Un puissant {self.quelEstTonSortFavori()} !")

    # Méthode utilitaire pour modifier l'énergie (protégée)
    def _modifier_energie(self, delta: int) -> None:
        # Change l'énergie d'un montant delta (peut être négatif).
        # On protège pour que l'énergie ne devienne jamais négative.
        self.__energie += int(delta)
        if self.__energie < 0:
            self.__energie = 0

    @abstractmethod
    def manger(self) -> None:
        # Méthode abstraite: chaque sous-classe doit dire comment elle récupère de l'énergie.
        pass


# --------------------- Sous-classes ---------------------

class Eleve(EtreMagique):
    """Un élève : peut apprendre des sorts, lancer son sort (et perdre de l'énergie).
    Par défaut: énergie = 50."""

    def __init__(self, nom: str, niveau_etude: int = 1, energie: int = 50, sort_favori: str = 'Lumos'):
        # On appelle le constructeur de la classe parente pour initialiser
        # le nom, l'énergie et le sort favori.
        super().__init__(nom, energie, sort_favori)
        self.niveau_etude = niveau_etude
        # Un ensemble de sorts connus par l'élève (on commence par son sort favori).
        self.sorts_connus = {sort_favori}

    # Surcharge de quelEstTonNom pour personnaliser
    def quelEstTonNom(self) -> str:
        return f"l'élève {super().quelEstTonNom()}"

    # Enrichissement de la présentation via super()
    def se_presenter(self) -> None:
        # On réutilise la présentation de la classe parente puis on ajoute le niveau.
        super().se_presenter()
        print(f"Je suis au niveau d'étude {self.niveau_etude}.")

    def apprendre_un_sort(self, nouveau_sort: str) -> None:
        # Ajoute un sort à l'ensemble des sorts connus.
        self.sorts_connus.add(nouveau_sort)
        print(f"{self.quelEstTonNom()} a appris le sort '{nouveau_sort}'.")

    def lancerSonSort(self) -> None:
        # Lancer son sort favori coûte de l'énergie.
        sort = self.quelEstTonSortFavori()
        print(f"{self.quelEstTonNom()} lance {sort} !")
        self._modifier_energie(-10)  # coût fixe pour l'exemple
        print(f"Énergie restante: {self.quelleEstTonEnergie()}")

    def manger(self) -> None:
        # Manière dont un élève récupère de l'énergie : à la cantine.
        print(f"{self.quelEstTonNom()} mange à la cantine pour récupérer de l'énergie.")
        self._modifier_energie(+20)
        print(f"Énergie après repas: {self.quelleEstTonEnergie()}")


class Professeur(EtreMagique):
    """Un professeur peut enseigner un sort à un élève.
    Par défaut: énergie = 100."""

    def __init__(self, nom: str, nb_eleves_formes: int = 0, energie: int = 100, sort_favori: str = 'Lumos'):
        super().__init__(nom, energie, sort_favori)
        self.nb_eleves_formes = int(nb_eleves_formes)

    def quelEstTonNom(self) -> str:
        return f"Professeur {super().quelEstTonNom()}"

    def se_presenter(self) -> None:
        super().se_presenter()
        print(f"Nombre d'élèves formés : {self.nb_eleves_formes}.")

    def enseigner(self, sort: str, eleve: Eleve) -> None:
        # Vérification simple : on ne peut enseigner qu'à un Eleve.
        if not isinstance(eleve, Eleve):
            raise TypeError("Un professeur ne peut enseigner qu'à un Eleve.")
        eleve.apprendre_un_sort(sort)
        self.nb_eleves_formes += 1
        print(f"{self.quelEstTonNom()} a enseigné '{sort}' à {eleve.quelEstTonNom()}.")

    def manger(self) -> None:
        # Les professeurs mangent à la table d'honneur.
        print(f"{self.quelEstTonNom()} mange à la table d'honneur.")
        self._modifier_energie(+30)
        print(f"Énergie après repas: {self.quelleEstTonEnergie()}")


class Creature(EtreMagique):
    """Une créature mystique : peut attaquer ou protéger.
    Par défaut: énergie = 150, puissance = 150."""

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
        # Inflige des dégâts à la cible (réduit son énergie).
        if not isinstance(cible, EtreMagique):
            raise TypeError("La cible doit être un être magique.")
        print(f"{self.quelEstTonNom()} attaque {cible.quelEstTonNom()} et inflige {dommage} dégâts !")
        cible._modifier_energie(-dommage)

    def proteger(self, allie: EtreMagique, bonus: int = 15) -> None:
        # Donne de l'énergie à un allié.
        if not isinstance(allie, EtreMagique):
            raise TypeError("L'allié doit être un être magique.")
        print(f"{self.quelEstTonNom()} protège {allie.quelEstTonNom()} et lui donne {bonus} énergie.")
        allie._modifier_energie(+bonus)

    def manger(self) -> None:
        # Les créatures se nourrissent d'énergie cosmique.
        print(f"{self.quelEstTonNom()} se nourrit d'énergie cosmique.")
        self._modifier_energie(+40)
        print(f"Énergie après repas: {self.quelleEstTonEnergie()}")


class Gardien(Creature):
    """Un Gardien protège un lieu. Sa puissance dépend du lieu.

    Il termine toutes ses phrases par 'Hummm...' et peut effrayer les intrus.
    """

    def __init__(self, nom: str, lieu: str = 'la Tour des Anciens', puissance: int = None, energie: int = 200, sort_favori: str = 'Lumos'):
        # Si aucune puissance n'est fournie, on calcule une puissance selon le lieu.
        # C'est une règle simple pour faire varier la puissance en fonction du lieu protégé.
        if puissance is None:
            if 'Tour' in lieu:
                puissance = 200
            elif 'Temple' in lieu:
                puissance = 300
            else:
                puissance = 150
        # On appelle le constructeur de Creature avec le type 'Gardien'
        super().__init__(nom, type_creature='Gardien', puissance=puissance, energie=energie, sort_favori=sort_favori)
        self.lieu = lieu

    # Termine toutes ses phrases par "Hummm..."
    def parler(self, texte: str) -> None:
        # On ajoute le 'Hummm...' et on utilise la méthode parler de la classe parente.
        super().parler(texte + " Hummm...")

    def se_presenter(self) -> None:
        # Le gardien dit quel lieu il garde, puis la présentation normale.
        print(f"{self.quelEstTonNom()} garde {self.lieu}.")
        super().se_presenter()

    def effrayer(self, intrus: EtreMagique) -> None:
        # Fait perdre beaucoup d'énergie à l'intrus et signale l'effroi.
        print(f"{self.quelEstTonNom()} effraie {intrus.quelEstTonNom()} ! Hummm...")
        intrus._modifier_energie(-30)

    def manger(self) -> None:
        # Le gardien médite pour récupérer beaucoup d'énergie.
        print(f"{self.quelEstTonNom()} médite pour recharger son énergie. Hummm...")
        self._modifier_energie(+50)
        print(f"Énergie après méditation: {self.quelleEstTonEnergie()} Hummm...")


class Directeur(Professeur):
    """Un Directeur est un professeur spécial avec des pouvoirs administratifs.

    Il peut nommer des élèves, révoquer des professeurs et rassembler tout le monde.
    Il a aussi un titre honorifique par défaut 'Grand Maître'.
    """

    def __init__(self, nom: str, titre: str = 'Grand Maître', nb_eleves_formes: int = 0, energie: int = 120, sort_favori: str = 'Lumos'):
        super().__init__(nom, nb_eleves_formes=nb_eleves_formes, energie=energie, sort_favori=sort_favori)
        self.titre = titre

    def quelEstTonNom(self) -> str:
        # Force l'appellation 'Directeur N' — même si la méthode parent dit autre chose.
        return f"Directeur {super().quelEstTonNom().replace('Professeur ', '')}"

    def se_presenter(self) -> None:
        # Le Directeur se présente en rappelant son titre et en exigeant le bon titre.
        print(f"{self.quelEstTonNom()}, titre: {self.titre}.")
        print(f"Je ne supporte pas qu'on m'appelle autrement que '{self.quelEstTonNom()}'.")
        print(f"Énergie: {self.quelleEstTonEnergie()}.")

    def nommer(self, eleve: Eleve, nouveau_nom: str) -> None:
        # Ici on change le nom privé de l'élève en utilisant le name-mangling.
        # C'est un peu comme ouvrir le coffre: on s'en sert seulement parce que
        # le Directeur a ce pouvoir dans notre histoire.
        if not isinstance(eleve, Eleve):
            raise TypeError("On ne peut nommer que des élèves.")
        eleve._EtreMagique__nom = nouveau_nom
        print(f"{self.quelEstTonNom()} a nommé l'élève. Nouveau nom: {eleve.quelEstTonNom()}.")

    def revoquer(self, professeur: Professeur) -> None:
        # Change le nom du professeur révoqué (simple signal dans notre modèle).
        if not isinstance(professeur, Professeur):
            raise TypeError("On ne peut révoquer que des professeurs.")
        professeur._EtreMagique__nom = 'Professeur révoqué'
        print(f"{self.quelEstTonNom()} a révoqué un professeur. Nouveau nom: {professeur.quelEstTonNom()}.")

    def rassembler(self, liste_etres: list) -> None:
        # Affiche la liste des êtres rassemblés.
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
