import time
#1) .txt --> list(listov) ===> nase sudoku textovy subor
#2) check(x,y,n) kde a co ukladam

fr = open("sudoku.txt", "r")
sudoku = []
for riadok in fr:
    temp = []
    for cislo in riadok.strip().split(","):
        cislo = int(cislo)
        temp.append(cislo)
    sudoku.append(temp)

def kontrola(x,y,n):
    for i in range(9):
        if sudoku[y][i] == n or sudoku[i][x] == n:
            return False
    zaciatok_x = (x//3)*3
    zaciatok_y = (y//3)*3
    for i in range(zaciatok_x,zaciatok_x+3):
        for j in range(zaciatok_y,zaciatok_y+3):
            if sudoku[j][i] == n:
                return False
    return True

def rekurzivne_riesenie_sudoku():
    global sudoku
    for y in range(9):
        for x in range(9):
            if sudoku[y][x] == 0:
                for i in range(1,10):
                    if kontrola(x,y,i):
                        sudoku[y][x] = i
                        rekurzivne_riesenie_sudoku()
                        sudoku[y][x] = 0
                return
    for riadok in sudoku:
        print(riadok)


# for riadok in sudoku:
#     print(riadok)
zaciatok = time.time()
rekurzivne_riesenie_sudoku()
print(time.time()-zaciatok)
print(dir(time))