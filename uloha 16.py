fr = open("mena_zamestnancov.txt","r",encoding="cp1250")
riadky = [riadok.strip() for riadok in fr]
polovica = len(riadky)//2

mena_list = riadky[:polovica]
priezvyska_list = riadky[polovica:]

print(f"pocet mien je: {len(mena_list)}")

najdlhsie_meno = max(len(meno) for meno in mena_list)
najdlhsie_priezvisko = max(len(priezvisko) for priezvisko in priezvyska_list)

print(najdlhsie_meno)
print(najdlhsie_priezvisko)

fw = open("vystup.txt", "w", encoding="utf-8")
for meno, priezvisko in zip(mena_list,priezvyska_list):
    fw.write(f"{meno.ljust(najdlhsie_meno+2)}{priezvisko}\n")