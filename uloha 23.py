def sifruj(riadok,kluc):
    zasifrovane = ""
    idx = 0
    for znak in riadok:
        if "a" <= znak <= "z":
            posun = (ord(kluc[idx % len(kluc)])) - ord("a")
            nova = (ord(znak) - ord("a") + posun + 1) % 26
            zasifrovane += chr(ord("a")+nova)
            idx += 1
        else:
            zasifrovane += znak
            idx += 1
    return zasifrovane

def desifruj(riadok,kluc):
    desifrovane = ""
    idx = 0
    for znak in riadok:
        if "a" <= znak <= "z":
            posun = (ord(kluc[idx % len(kluc)])) - ord("a")
            nova = (ord(znak) - ord("a") - posun - 1) % 26
            desifrovane += chr(ord("a")+nova)
            idx += 1
        else:
            desifrovane += znak
            idx += 1
    return desifrovane

s_or_d = input(f"sifrovat - s: " + "desifrovat - d: ").strip().lower()
kluc = input("zadajte kluc: ").lower().strip()

vstup = "vstupny_text.txt." if s_or_d == "s" else "zasifrovany_text_1.txt"
with open(vstup,"r" ,encoding="windows-1250") as fr, open("vystup_s_or_d.txt", "w", encoding="utf-8") as fw:
    if s_or_d == "s":
        for riadok in fr:
            fw.write(sifruj(riadok,kluc))
    else:
        for riadok in fr:
            fw.write(desifruj(riadok,kluc))