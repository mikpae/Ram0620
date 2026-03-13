#Kodutöö II

#Mikk Pae

#13/03/26

from abc import ABC, abstractmethod #Impordin koodis vajalikud elemendid
import random

class Tegelane(ABC):

    #Konstruktor - käivitub kui luuakse uus objekt
    def __init__(self, nimi, elu):
        self._nimi = nimi      #Tegelase nimi
        self._elu = elu        #Elu (kapseldatud)

    #Kontrollib kas tegelane on elus
    def on_elus(self):
        return self._elu > 0

    
    def võta_kahju(self, kahju): #Funktsioon elude jälgimiseks

        self._elu -= kahju

        # elu ei tohi minna alla 0
        if self._elu < 0:
            self._elu = 0

        print(f"{self._nimi} kaotas {kahju} elu. Elu alles: {self._elu}")

    @abstractmethod #Abstraktne meetod, mille kõik alamklassid peavad realiseerima
    def rünnak(self, vastane):
        pass



class Sõdalane(Tegelane): #Tegelase klass "Sõdalane", pärib üldklassi "Tegelane" atribuudid

    def __init__(self, nimi):
        super().__init__(nimi, 100)  #Sõdalase elud (100)

    # sõdalase rünnak
    def rünnak(self, vastane):

        kahju = random.randint(10, 20)

        print(f"{self._nimi} virutas vasaraga!")

        vastane.võta_kahju(kahju)


class Maag(Tegelane): #Tegelase klass "Maag", pärib üldklassi "Tegelane" atribuudid

    def __init__(self, nimi):
        super().__init__(nimi, 80) #Maagi elud (80)
        self._mana = 50 #Mana, mida läheb vaja manamiseks

    def rünnak(self, vastane): 

        if self._mana > 0: #Kontrollib kas mana on, et loitsida

            kahju = random.randint(15, 25) #Rünnaku dmg

            self._mana -= 5 #Mana arvestatakse maha

            print(f"{self._nimi} manab maagiat! Mana alles: {self._mana}")

            vastane.võta_kahju(kahju)

        else:
            print(f"{self._nimi} on mana otsas!") #Juhul kui mana pole, ei saa loitsida


class Vibukütt(Tegelane): #Tegelase klass "Vibukütt", pärib üldklassi "Tegelane" atribuudid, toimib funktsionaalselt nagu "Maag"

    def __init__(self, nimi):
        super().__init__(nimi, 90)
        self._nooled = 10

    def rünnak(self, vastane):

        if self._nooled > 0:

            kahju = random.randint(10, 20)

            self._nooled -= 1

            print(f"{self._nimi} lasi vibuga! Nooli alles: {self._nooled}")

            vastane.võta_kahju(kahju)

        else:
            print(f"{self._nimi} nooled on otsas!")


def loo_tegelased(indeks): #Funktsioon tegelaste loomiseks

    indeks += 1

    while True:

        nimi = input(f"Palun sisesta {indeks}. tegelase nimi: ") #Mängija paneb oma tegelasele nime

        tegelane = input(
            f"Palun sisesta {indeks}. oma tegelase klass (Maag, Sõdalane või Vibukütt): " #Mängija valib enda tegelase klassi
        ).lower()

        if tegelane == "maag":
            return Maag(nimi)

        elif tegelane == "sõdalane":
            return Sõdalane(nimi)

        elif tegelane == "vibukütt":
            return Vibukütt(nimi)

        else:
            print("Esines viga! Palun vali: Maag, Sõdalane või Vibukütt")


def lahing(t1, t2): #Lahingu funktsioon

    print("\nTuul ulub, rongad kraaksuvad... algamas on eepiline võitlus!")
    print(f"Lahinguväljal kohtuvad {t1._nimi} ja {t2._nimi}\n")

    voor = 1

    while t1.on_elus() and t2.on_elus(): #Lahing kestab kuni mõlemad on elus

        print(f"--- Voor {voor} ---")

        #Esimene tegelane ründab
        t1.rünnak(t2)

        #Kontroll kas vastane suri
        if not t2.on_elus():
            break

        #Teine tegelane ründab
        t2.rünnak(t1)

        print()

        voor += 1

    print("\nLahing on läbi!")

    if t1.on_elus():
        print(f"Võitja on {t1._nimi}!")
    else:
        print(f"Võitja on {t2._nimi}!")

#Tegelased
t1 = loo_tegelased(0)
t2 = loo_tegelased(1)

#Start
lahing(t1, t2)