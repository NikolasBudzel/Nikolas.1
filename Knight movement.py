rozmer = 7
sachovnica = [[0]*rozmer for i in range(rozmer)]

def knight(x,y,n):
    global sachovnica
    if n == rozmer**2+1:
        for riadok in sachovnica:
            print(riadok)
        print("-----------------------")
    else:
        if x >=0 and y >=0 and x<rozmer and y<rozmer:
            if sachovnica[x][y] == 0:
                sachovnica[x][y] = n
                knight(x+2,y-1,n+1)
                knight(x+2,y+1,n+1)
                knight(x-2,y+1,n+1)
                knight(x-2,y-1,n+1)
                knight(x-1,y+2,n+1)
                knight(x-1,y-2,n+1)
                knight(x+1,y-2,n+1)
                knight(x+1,y+2,n+1)
                sachovnica[x][y] = 0
            else:
                return
        else:
            return
knight(0,0,1)