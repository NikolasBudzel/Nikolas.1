text = input()
okr1= 0
okr2= 0
hran1= 0
hran2= 0
kuc1= 0
kuc2 = 0
for i in text:
    if i == "(":
        okr1+=1
    if i == ")":
        okr2+=1
    if i == "[":
        hran1+=1
    if i == "]":
        hran2+=1
    if i == "{":
        kuc1+=1
    if i == "}":
        kuc2+=1
if okr1 == okr2 and hran2==hran1 and kuc1==kuc2:
    print("ano")
else:
    print("nie")