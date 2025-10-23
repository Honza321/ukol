import random

class Osoba:
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.vek = vek

    def predstav_se(self):
        print(f"Ahoj, jmenuji se {self.jmeno} a je mi {self.vek} let.")

class Student(Osoba):
    def __init__(self, jmeno, vek, trida):
        super().__init__(jmeno, vek)
        self.trida = trida

    def studovat(self):
        prisel = random.choice([True, False])
        if prisel:
            print(f"{self.jmeno} ({self.trida}) dnes dorazil do školy.")
        else:
            print(f"{self.jmeno} ({self.trida}) dnes chybí.")

class Zamestnanec(Osoba):
    def __init__(self, jmeno, vek, platova_trida):
        super().__init__(jmeno, vek)
        self.platova_trida = platova_trida

    def pracovat(self):
        print(f"{self.jmeno} pracuje v platové třídě {self.platova_trida}.")

class Ucitel(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, predmet):
        super().__init__(jmeno, vek, platova_trida)
        self.predmet = predmet

    def pracovat(self):
        print(f"Učitel {self.jmeno} právě vyučuje předmět {self.predmet}.")

    def zhodnotit_den(self):
        prisny = random.choice([True, False])
        if prisny:
            print(f"Učitel {self.jmeno} je dnes přísný a dal test z {self.predmet}. ")
        else:
            print(f"Učitel {self.jmeno} je dnes hodný a pustil studenty dřív. ")

class Sekretarka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, oddeleni):
        super().__init__(jmeno, vek, platova_trida)
        self.oddeleni = oddeleni

    def pracovat(self):
        print(f"Sekretářka {self.jmeno} z oddělení {self.oddeleni} právě zpracovává dokumenty.")

    def organizovat_schuzky(self):
        vysledek = random.choice(["všechny schůzky perfektně zorganizovala", 
                                  "zapomněla na jednu schůzku", 
                                  "přesunula schůzku na špatný čas"])
        print(f"Sekretářka {self.jmeno} {vysledek}.")

class Kucharka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, kuchyne):
        super().__init__(jmeno, vek, platova_trida)
        self.kuchyne = kuchyne

    def pracovat(self):
        print(f"Kuchařka {self.jmeno} vaří v kuchyni {self.kuchyne}.")

    def pripravit_menu(self):
        kvalita = random.choice(["vynikající", "dobré", "průměrné", "nepovedené"])
        print(f"Kuchařka {self.jmeno} dnes připravila {kvalita} jídlo.")

class Uklizecka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, smena):
        super().__init__(jmeno, vek, platova_trida)
        self.smena = smena

    def pracovat(self):
        print(f"Uklízečka {self.jmeno} pracuje na {self.smena} směně.")

    def naplanovat_uklid(self):
        kvalita = random.choice(["perfektně uklizeno", "uklizeno jen částečně", "úklid se nestihl"])
        print(f"Uklízečka {self.jmeno} má dnes {kvalita}.")

if __name__ == "__main__":
    osoby = [
        Student("Karel", 16, "2.B"),
        Ucitel("Jana", 35, 10, "Matematika"),
        Sekretarka("Lenka", 42, 8, "Studijní oddělení"),
        Kucharka("Marie", 50, 6, "Školní kuchyně"),
        Uklizecka("Eva", 45, 5, "odpolední")
    ]

    print("\n=== ŠKOLNÍ DEN ZAČÍNÁ ===\n")

    for osoba in osoby:
        osoba.predstav_se()
        if isinstance(osoba, Student):
            osoba.studovat()
        elif isinstance(osoba, Ucitel):
            osoba.pracovat()
            osoba.zhodnotit_den()
        elif isinstance(osoba, Sekretarka):
            osoba.pracovat()
            osoba.organizovat_schuzky()
        elif isinstance(osoba, Kucharka):
            osoba.pracovat()
            osoba.pripravit_menu()
        elif isinstance(osoba, Uklizecka):
            osoba.pracovat()
            osoba.naplanovat_uklid()

    print("\n=== KONEC ŠKOLNÍHO DNE ===")
