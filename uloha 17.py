tabulka = {
    0: [" "],
    1: ["A", "B", "C"],
    2: ["D", "E", "F"],
    3: ["G", "H", "I"],
    4: ["J", "K", "L"],
    5: ["M", "N", "O"],
    6: ["P", "Q", "R"],
    7: ["S", "T", "U"],
    8: ["V", "W", "X"],
    9: ["Y", "Z"]
}

kody = {}
for cislo, znaky in tabulka.items():
    for i, znak in enumerate(znaky):
        kody[znak] = str(cislo)*(i+1)

veta = input("Zadaj vetu: ")
sifra = []
pocitadlo = {str(i): 0 for i in range(10)}

for znak in veta:
    kod = kody[znak]
    sifra.append(kod)
    for c in kod:
        pocitadlo[c] += 1

print(" ".join(sifra))

max_pocet = max(pocitadlo.values())
najcastejsie = [cislo for cislo, pocet in pocitadlo.items() if pocet == max_pocet and pocet > 0]

print("najcastejsie zvolene policka:", " ".join(najcastejsie))