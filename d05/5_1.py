from itertools import permutations,product
import re
inst = "[6] [bksp] [*8] [9] [1->9] [0->4] [/3] [*9] [oct]".split()
#inst = "[9] [*9] [/2] [1->9] [oct] [bksp]".split()
vsetky = []
vsetky += [[x] for x in inst]
vsetky += list(product(inst,repeat=2))
vsetky += list(product(inst,repeat=3))

print(inst)
print(vsetky)

def interpretuj(x):
    r = 0
    for i in x:
        print(x,i)
        if i[2] == "-":
            print("zmena", i, x)
            r = int(str(r).replace(i[1],i[4]))
        elif re.match(r"\d",i[1:-1]):
            print("cislica",i,x)
            r = int(str(r)+i[1])
        elif i[1] == "*":
            print("nasobenie", i, x)
            r *= int(i[2])
        elif i[1] == "/":
            print("delenie", i, x)
            r = r // int(i[2])

        elif i == "[oct]":
            print("osem", i, x)
            r = int(str(oct(r))[2:])
        else:
            print("mazanie",i,x)
            if len(str(r))>1:
                r = int (str(r)[:-1])
            else:
                r = 0
    print("vysledok",r)
    return(r)

vysledky = set()
for x in vsetky:
    vysledky.add(interpretuj(x))

print(vysledky,sum(vysledky))