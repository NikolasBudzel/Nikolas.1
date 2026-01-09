from PIL import Image, ImageDraw
# riadok = [False]*8
# sachovnica = [riadok]*8
# sachovnica[3][4] = True
# print(sachovnica)

#back tracking ====> skumanie vsetkych stavov

size = 8
velkost_pola_v_pixeloch = 20
#for i in range(size):
#   temp = []
#   for j in range(size):
#       temp.append(0)
#   sachovnica.append(temp)
sachovnica = [([0]*size) for i in range(size)]

def check(x,y):
    # vracat True alebo False
    for i in range(size):
        if sachovnica[y][i] == 1 or sachovnica[i][x] == 1:
            return False
        for i in range(size):#y suradnica - riadok
            for j in range(size):#x suradmice - hodnota v riadku
                if i+j == x+y:
                    if sachovnica[i][j] == 1:
                        return False
                if i-j == y-x:
                    if sachovnica[i][j] == 1:
                        return False
    return True

def create_chessboard():
    # vytvor obrazok, striedanie ciernych a bielych policok
    # prechadzaj nasu sachovnicu, kde je 1 nakresli cerveny kruzok
    # save obrazok do foldra/ adresara stavy
    obrazok = Image.new("RGB",(size*velkost_pola_v_pixeloch,size*velkost_pola_v_pixeloch),"white")
    platno = ImageDraw.Draw(obrazok)
    for y in range(size):
        for x in range(size):
            if (x+y)%2 == 1:
                obrazok.


count = 0
def rekurzivna_drticka(n):
    global sachovnica
    global count
    if n==size:
        print(sachovnica)
        print("------------------------------------------------------------")
        count +=1
        create_chessboard()
    else:
        for x in range(size):
            if check(x,n):
                sachovnica[n][x] = 1
                rekurzivna_drticka(n+1)
                sachovnica[n][x] = 0

rekurzivna_drticka(0)
print(count)