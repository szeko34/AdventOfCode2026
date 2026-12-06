from itertools import permutations,product
import re
inst = "[6] [bksp] [*8] [9] [1->9] [0->4] [/3] [*9] [oct]".split()
#inst = "[9] [*9] [/2] [1->9] [oct] [bksp]".split()
vsetky = []
vsetky += [[x] for x in inst]


def interpretuj(x):
    r = 0
    koniec=False
    for i in x:

       # print(x,i)
        if i[2] == "-":
         #   print("zmena", i, x)
            r = int(str(r).replace(i[1],i[4]))
        elif re.match(r"\d",i[1:-1]):
          #  print("cislica",i,x)
            if len(str(int(str(r)+i[1]))) <= 4:
                r = int(str(r)+i[1])
            else:
                koniec = True
        elif i[1] == "*":
           # print("nasobenie", i, x)
            if len(str(r *  int(i[2]))) <= 4:
                r = r *  int(i[2])
            else:
                koniec = True
        elif i[1] == "/":
           # print("delenie", i, x)
            r = r // int(i[2])

        elif i == "[oct]":
           # print("osem", i, x)
            if len(str(int(str(oct(r))[2:]))) <= 4:
                r = int(str(oct(r))[2:])
            else:
                koniec = True
        else:
           # print("mazanie",i,x)
            if len(str(r))>1:
                r = int (str(r)[:-1])
            else:
                r = 0
    print("vysledok",r)
    if r==0:
        koniec = True
    return(r,koniec)

vysledky = set()
nove=["CCCCC"]
n = 1
while nove != []:
    nove=[]
    for x in vsetky:
        r,k = interpretuj(x)
        if r not in vysledky:
            vysledky.add(r)
        else:
            k = True
        if not k:
            nove.append(x)
    print("opat",nove)
    vsetky = []
    for i in nove:
        for j in inst:
            vsetky.append(i+[j])
    print("vsetky",vsetky)

print(vysledky,sum(vysledky))