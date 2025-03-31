def spracuj_riadok(riadok):
    # Výstupný reťazec pre 0 a 1
    vysledok = ""
    # Prechádzame riadok po dvojiciach (každý pixel je 2 znaky)
    for i in range(0, len(riadok), 2):
        pixel = riadok[i:i+2]  # Zoberieme 2 znaky (napr. "ff")
        hodnota = int(pixel, 16)  # Prevedieme šestnástkové číslo na desiatkové
        # Ak je hodnota < 128 (tmavší odtieň), dáme 0, inak 1
        if hodnota < 128:
            vysledok += "0"
        else:
            vysledok += "1"
        # Pridáme medzeru, ak nie je posledný pixel
        if i < len(riadok) - 2:
            vysledok += " "
    return vysledok

# Otvoríme vstupný súbor
with open("ciernobiely_obrazok_1.txt", "r") as vstupny_subor:
    # Prečítame prvý riadok - rozmery obrázka
    rozmery = vstupny_subor.readline().strip().split()
    sirka = int(rozmery[0])  # Šírka obrázka
    vyska = int(rozmery[1])  # Výška obrázka
    pocet_bodov = sirka * vyska  # Počet všetkých pixelov

    # Vypíšeme šírku, výšku a počet bodov
    print(f"Šírka obrázka: {sirka}")
    print(f"Výška obrázka: {vyska}")
    print(f"Počet všetkých bodov: {pocet_bodov}")

    # Prečítame prvý riadok obrázka a spracujeme ho
    prvy_riadok = vstupny_subor.readline().strip()
    spracovany_prvy = spracuj_riadok(prvy_riadok)
    print(f"Spracovaný prvý riadok: {spracovany_prvy}")

    # Prečítame všetky riadky a uložíme ich do zoznamu
    riadky = [prvy_riadok]  # Pridáme už prečítaný prvý riadok
    for riadok in vstupny_subor:
        riadky.append(riadok.strip())

# Vytvoríme výstupný súbor
with open("konverzia_suboru_1_vystup.txt", "w") as vystupny_subor:
    # Zapíšeme rozmery na prvý riadok
    vystupny_subor.write(f"{sirka} {vyska}\n")
    # Spracujeme a zapíšeme každý riadok
    for riadok in riadky:
        spracovany_riadok = spracuj_riadok(riadok)
        vystupny_subor.write(f"{spracovany_riadok}\n")

print("Konverzia dokončená, výsledok je v súbore 'konverzia_suboru_1_vystup.txt'.")