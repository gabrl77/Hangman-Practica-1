import random as rd
import time
import os

#am folosit class pentru a scrie tot ce am nevoie din partea de dictionar mai precis cuvinte_lb_romana
class Dictionar:
    @staticmethod
    def incarca_dictionar():
        dictionar = []
        try:
            with open(r"data/cuvinte_lb_romana.txt", 'r', encoding='utf-8') as f:
                content = f.read().strip()
            linii = content.split('\n')

            for linie in linii:
                linie = linie.strip()
                if not linie:
                    continue

                if ',' in linie:
                    cuvinte = [cuv.strip() for cuv in linie.split(',') if cuv.strip()]
                    dictionar.extend(cuvinte)
                else:
                    dictionar.append(linie)
            return dictionar

        except FileNotFoundError:
            print("EROARE: Fisierul data/cuvinte_lb_romana.txt nu a fost gasit!")
            return []
        except Exception as e:
            print(f"Eroare la citirea fisierului: {e}")
            return []

    @staticmethod
    def gaseste_paternuri(cuvant):
        paternuri = []
        for i in range(len(cuvant)):
            if cuvant[i] != '*':
                paternuri.append((i, cuvant[i]))
        return paternuri

    @staticmethod
    def extrage_litere(cuvant):
        litere = []
        for c in cuvant:
            if c != '*':
                litere.append(c)
        return litere

    #cea mai buna metoda ca sa existe cat mai putine incercari adaug un dictionar compar cuvantul
    #de gasit cu dictionarul pana cand gaseste cuvantul potrivit daca nu continua cu shuffle
    @staticmethod
    def cuvinte_similare(lungime, paternuri, litere_gresite, prima, ultima):
        dictionar = Dictionar.incarca_dictionar()
        if not dictionar:
            return []

        similare = []
        for cuv in dictionar:
            if len(cuv) != lungime:
                continue
            if prima and cuv[0].lower() != prima.lower():
                continue
            if ultima and cuv[-1].lower() != ultima.lower():
                continue

            potrivit = True
            for poz, lit in paternuri:
                if poz >= len(cuv) or cuv[poz].lower() != lit.lower():
                    potrivit = False
                    break

            gresita = False
            for lg in litere_gresite:
                if lg.lower() in cuv.lower():
                    gresita = True
                    break

            if potrivit and not gresita:
                similare.append(cuv)
        return similare

    @staticmethod
    def frecventa_litere(cuvinte, litere_cunoscute, litere_gresite):
        frecv = {}
        for cuv in cuvinte:
            for lit in cuv:
                lit_mic = lit.lower()
                if (lit_mic not in [l.lower() for l in litere_cunoscute] and
                        lit_mic not in [l.lower() for l in litere_gresite]):
                    frecv[lit_mic] = frecv.get(lit_mic, 0) + 1
        sortate = sorted(frecv.items(), key=lambda x: x[1], reverse=True)
        return [lit for lit, _ in sortate]

    @staticmethod
    def alfabet_rom():
        return ['a', 'ă', 'â', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'î', 'j',
                'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 'ș', 't', 'ț', 'u',
                'v', 'w', 'x', 'y', 'z']

def incarca_date_din_fisier():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(r"data/cuvinte_de_verificat.txt"):
        print("Fisierul 'data/cuvinte_de_verificat.txt' nu exista. Se creeaza cu date de test...")
        with open(r"data/cuvinte_de_verificat.txt", 'w', encoding='utf-8') as f:
            f.write("1;c***;casa\n")
            f.write("2;m***;masa\n")
            f.write("3;**rt*;carte\n")
            f.write("4;p**t*;parte\n")
            f.write("5;m**e;mare\n")
            f.write("6;c**e;cale\n")
        print("Fisier creat cu succes!")

    try:
        with open(r"data/cuvinte_de_verificat.txt", 'r', encoding='utf-8-sig') as f:
            linii = f.read().splitlines()

        linii = [l for l in linii if l.strip()]
        if not linii:
            print("Fisierul este gol!")
            return {}

        #pentru nu a lua si primul rand din cuvinte_de_verificat am folosit sa inceapa direct cu a doua linie
        date = {}
        for i, linie in enumerate(linii, 1):
            if linie.lower().startswith("game_id"):
                continue
            p = linie.split(';')
            if len(p) >= 3:
                date[i] = [p[1], p[2]]
        return date

    except Exception as e:
        print(f"Eroare la citirea datelor: {e}")
        return {}

def extrage_info_din_cuvant(cuvant):
    paternuri = Dictionar.gaseste_paternuri(cuvant)
    litere = Dictionar.extrage_litere(cuvant)
    prima, ultima = '', ''
    if cuvant[0] != '*':
        prima = cuvant[0]
    if cuvant[-1] != '*':
        ultima = cuvant[-1]
    return paternuri, prima, ultima, litere

def rezolva_joc(cuvant_start, solutie):
    corecte = []
    gresite = []
    secventa = []
    alfabet = list("aăâbcdefghiîjklmnopqrsștțuvwxyz")

    while cuvant_start != solutie:
        info = extrage_info_din_cuvant(cuvant_start)
        similare = Dictionar.cuvinte_similare(len(cuvant_start), info[0], gresite, info[1], info[2])

        if similare:
            alfabet_opt = Dictionar.frecventa_litere(similare, info[3], gresite)
        else:
            alfabet_opt = [l for l in alfabet if l not in corecte + gresite]
            rd.shuffle(alfabet_opt)

        #aici este despre ce am spus mai devreme de shuffle daca nu mai are cuvinte in dictionar merge cu shuffle pana gaseste
        if not alfabet_opt:
            litere_ramase = [l for l in alfabet if l not in corecte + gresite]
            if litere_ramase:
                rd.shuffle(litere_ramase)
                alfabet_opt = litere_ramase
            else:
                print("S-au epuizat toate literele posibile pentru cuvantul:", solutie)
                break

        lit = alfabet_opt[0]
        corecta = False
        for i in range(len(solutie)):
            if lit == solutie[i].lower():
                corecta = True
                cuvant_start = cuvant_start[:i] + solutie[i] + cuvant_start[i + 1:]

        if corecta:
            corecte.append(lit)
        else:
            gresite.append(lit)
        secventa.append(lit)

    status = "OK" if cuvant_start == solutie else "FAIL"
    total = len(corecte) + len(gresite)
    secventa_str = " ".join(secventa)
    return total, cuvant_start, status, secventa_str

def porneste_joc(date):
    if not date:
        print("Nu exista date pentru joc.")
        return 0

    os.makedirs("results", exist_ok=True)

    with open(r"results/rezultate.txt", "w", encoding="utf-8") as f:
        f.write("game_id,total_incercari,cuvant_gasit,status,secventa_incercari\n")
        total_general = 0

        for id, (start, sol) in date.items():
            rezultat = rezolva_joc(start, sol)
            total_general += rezultat[0]
            f.write(f"{id},{rezultat[0]},{rezultat[1]},{rezultat[2]},{rezultat[3]}\n")

    return total_general

if __name__ == '__main__':
    date = incarca_date_din_fisier()
    start_timp = time.time()
    total = porneste_joc(date)
    end_timp = time.time()
    print(f'\nTimp rulare: {end_timp - start_timp:.2f} secunde')
    print('Total incercari in toate jocurile:', total)
