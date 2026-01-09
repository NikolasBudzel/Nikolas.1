k = int(input())
cisla = input().split()

cisla = [int(cislo) for cislo in cisla]

dic = {cislo:0 for cislo in cisla}
odpoved = []
for cislo in cisla:
    dic[cislo] += 1
    if dic[cislo] <= k:
        odpoved.append(cislo)
print(" ".join(map(str,odpoved)))
