fr = open("poprehadzovany_text1_vstup.txt","r",encoding="windows-1250")
fw = open("poprehadzovany_text1.txt.","w",encoding="utf-8")
import random
for riadok in fr:
     print(riadok.strip())
fr.seek(0)
print("")
for riadok in fr:
    slova = riadok.split()
    for slovo in slova:
        listik = list(slovo[1:-1:])
        random.shuffle(listik)
        print(slovo[0]+"".join(listik)+slovo[-1],end=" ")
        fw.write(slovo[0]+"".join(listik)+slovo[-1]+" ")
    print("")
    fw.write("\n")