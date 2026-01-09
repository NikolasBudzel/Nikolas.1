kopy = int(input())
pocty = input().split()

import random
pocty = [int(pocet) for pocet in pocty]

for i in range(len(pocty)):
    #print(pocty[i])
    for j in range(1,len(pocty)):
        #print(pocty[j])
        for k in range(2,len(pocty)):
            #print(pocty[k])
            if (pocty[i] + pocty[j] + pocty[k]) % 3 == 0:
                print(pocty[i],pocty[j],pocty[k])
                exit()