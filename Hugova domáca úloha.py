N = int(input())
cisla = input().split()
cisla = [int(cislo) for cislo in cisla]

# najviac_sucin = 0
# najmenej_sucin = 0
# najviac_podiel = 0
# najmenej_podiel = 0
najviac_sucin_cislo = [cisla[0],cisla[1]]
najmenej_sucin_cislo = [cisla[0],cisla[1]]
najviac_podiel_cislo = [cisla[0],cisla[1]]
najmenej_podiel_cislo = [cisla[0],cisla[1]]

for jedno in range(N):
    for druhe in range(N):
        if jedno != druhe:
            if cisla[jedno] * cisla[druhe] > najviac_sucin_cislo[0]*najviac_sucin_cislo[1]:
                najviac_sucin_cislo[0] = cisla[jedno]
                najviac_sucin_cislo[1] = cisla[druhe]
            if cisla[jedno] * cisla[druhe] < najmenej_sucin_cislo[0]*najmenej_sucin_cislo[1]:
                najmenej_sucin_cislo[0] = cisla[jedno]
                najmenej_sucin_cislo[1] = cisla[druhe]
            if cisla[jedno] / cisla[druhe] > najviac_podiel_cislo[0]/najviac_podiel_cislo[1]:
                najviac_podiel_cislo[0] = cisla[jedno]
                najviac_podiel_cislo[1] = cisla[druhe]
            if cisla[jedno] / cisla[druhe] < najmenej_podiel_cislo[0]/najmenej_podiel_cislo[1]:
                najmenej_podiel_cislo[0] = cisla[jedno]
                najmenej_podiel_cislo[1] = cisla[druhe]
print(" ".join(map(str,najviac_sucin_cislo)))
print(" ".join(map(str,najmenej_sucin_cislo)))
print(" ".join(map(str,najviac_podiel_cislo)))
print(" ".join(map(str,najmenej_podiel_cislo)))