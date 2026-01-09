import random

def pomiesaj(retazec):
    if len(retazec) <= 3:
        return retazec
    stred = list(retazec[1:-1])
    random.shuffle(stred)
    return retazec[0] + ''.join(stred) + retazec[-1]

def je_pismeno(znak):
    return znak.isalpha()

def transformuj_text(text):
    vysledok = ""
    slovo = ""
    for znak in text:
        if je_pismeno(znak):
            slovo += znak
        else:
            if slovo:
                vysledok += pomiesaj(slovo)
                slovo = ""
            vysledok += znak
    if slovo:
        vysledok += pomiesaj(slovo)
    return vysledok

vstupny_subor = "poprehadzovany_text_vstup2.txt"
vystupny_subor = "poprehadzovany_text.txt"

with open(vstupny_subor, "r", encoding="windows-1250") as f:
    text = f.read()

print(text)
print("")
vystupny_text = transformuj_text(text)
print(vystupny_text)

with open(vystupny_subor, "w", encoding="utf-8") as f:
    f.write(vystupny_text)

print(f"\n Výsledok bol uložený do súboru: {vystupny_subor}")
