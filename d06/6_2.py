subor = open("6.txt","r")
import sys
sys.setrecursionlimit(10000)


uzly={}

for x in subor:
    a = x.strip()
    v = a.split("-")
    v = [v[0],v[1].split(",")]
    print(v)
    if v[0] in uzly.keys():
        for i in v[1]:
            uzly[v[0]].add(i)
    else:
        uzly[v[0]]=set()
        for i in v[1]:
            uzly[v[0]].add(i)
    for i in v[1]:
        if i in uzly.keys():
            uzly[i].add(v[0])
        else:
            uzly[i]=set()
            uzly[i].add(v[0])

print(uzly)
rohy=[]
n = 0
for i in uzly.keys():
    if len(uzly[i])==2:
        rohy.append([i,uzly[i]])
        n+=1
    if n == 4:
        break

print("rohy",rohy)

cesta = uzly.copy()

kade = []
start = rohy[0]
kade.append(start)
cesta.pop(start[0])
dalej = True
print(start)
while dalej:
    for i in cesta.keys():
        if start[1].issubset(cesta[i]):
            if ([i,cesta[i]] in rohy) and dalej:

                start = [i, cesta[i]]
                kade.append(start)
                dalej = False
                print("koniec", kade)
                break
            else:
                cesta[i]=cesta[i].difference(start[1])
                start = [i,cesta[i]]
                kade.append(start)
            print(kade)

print(len(kade),kade[len(kade)//2])
print(uzly["2026"])

mapa = {}
def pridaj(x,y,co):
    global mapa,uzly
    mapa[(x,y)] = co
    print(co, uzly[co])
    uzly.pop(co)
    return 0

pridaj(0,0,"943")
#869 1066
#1066 1610
#1610 1617
#869 1617
pridaj(-1,0,"869")
pridaj(0,1,"1066")
pridaj(1,0,"1610")
pridaj(0,-1,"1617")

#{'869', '1066', '1610', '1617'}

print(mapa)

pouzite={"943","869","1066","1610","1617"}

def mapuj(x,y):
    if x > -20 and y < 20:
      rozsir(x - 1, y + 1, "lu")
    if x <20 and y < 20:
        rozsir(x + 1, y  + 1,"ru")
    if x > -20 and y > -20:
        rozsir(x-1, y - 1, "ld")
    if x < 20 and y > -20:
        rozsir(x + 1, y - 1, "rd")
def rozsir(x,y,kade):
    global mapa,uzly
   # print("idem",x,y,kade)
   # print(mapa)
    if len(uzly)<=0:
        return False
    else:
        smery={(-1,0),(0,1),(1,0),(0,-1)}
        comam=set()
        if (x-1,y) in mapa.keys():
            comam.add(mapa[(x-1,y)])
            smery.remove((-1,0))
        if (x,y+1) in mapa.keys():
            comam.add(mapa[(x,y+1)])
            smery.remove((0, 1))
        if (x+1,y) in mapa.keys():
            comam.add(mapa[(x+1,y)])
            smery.remove((1, 0))
        if (x,y-1) in mapa.keys():
            comam.add(mapa[(x,y-1)])
            smery.remove((0, -1))
        for a in uzly.keys():
            if comam.issubset(uzly[a]):
                mapa[(x,y)] = a
                uzly[a]=uzly[a].difference(comam)
                b = list(uzly[a])
               # print(b)
                if  len(b) > 0:


                    if kade=="lu":
                        for d in uzly:
                           # print(d)
                            if {b[0],mapa[(x,y-1)]}.issubset(uzly[d]):
                                mapa[(x-1,y)]=b[0]
                                if  len(b) > 1:
                                    mapa[(x,y+1)]=b[1]
                              #  print(mapa)
                                uzly.pop(a)

                                break
                            elif {b[0],mapa[(x+1,y)]}.issubset(uzly[d]):
                                mapa[(x,y+1)]=b[0]
                                if  len(b) > 1:
                                    mapa[(x-1,y)]=b[1]
                               # print(mapa)
                                uzly.pop(a)

                                break
                            elif len(b) > 1 and {b[1],mapa[(x,y-1)]}.issubset(uzly[d]) :
                                if  len(b) > 1:
                                    mapa[(x-1,y)]=b[1]
                                mapa[(x,y+1)]=b[0]
                             #   print(mapa)
                                uzly.pop(a)

                                break

                    elif kade=="ru":
                        for d in uzly:
                            # print(d)
                            if {b[0], mapa[(x, y - 1)]}.issubset(uzly[d]):
                                mapa[(x + 1, y)] = b[0]
                                if len(b) > 1:
                                    mapa[(x, y + 1)] = b[1]
                             #   print(mapa)
                                uzly.pop(a)

                                break
                            elif {b[0], mapa[(x - 1, y )]}.issubset(uzly[d]):
                                if len(b) > 1:
                                    mapa[(x + 1, y)] = b[1]
                                mapa[(x, y + 1)] = b[0]
                             #   print(mapa)
                                uzly.pop(a)

                                break
                            elif len(b) > 1 and {b[1], mapa[(x, y - 1)]}.issubset(uzly[d]):
                                if len(b) > 1:
                                    mapa[(x + 1, y)] = b[1]
                                mapa[(x, y + 1)] = b[0]
                            #    print(mapa)
                                uzly.pop(a)

                                break
                    elif kade=="ld":
                        for d in uzly:
                            # print(d)
                            if {b[0], mapa[(x, y + 1)]}.issubset(uzly[d]):
                                mapa[(x - 1, y)] = b[0]
                                if len(b) > 1:
                                    mapa[(x, y - 1)] = b[1]
                           #     print(mapa)
                                uzly.pop(a)

                                break
                            elif {b[0], mapa[(x+1, y )]}.issubset(uzly[d]):
                                if len(b) > 1:
                                    mapa[(x - 1, y)] = b[1]
                                mapa[(x, y - 1)] = b[0]
                            #    print(mapa)
                                uzly.pop(a)

                                break
                            elif len(b) > 1 and {b[1], mapa[(x, y + 1)]}.issubset(uzly[d]):
                                if len(b) > 1:
                                    mapa[(x - 1, y)] = b[1]
                                mapa[(x, y - 1)] = b[0]
                             #   print(mapa)
                                uzly.pop(a)

                                break
                    elif kade=="rd":
                        for d in uzly:
                            # print(d)
                            if {b[0], mapa[(x, y + 1)]}.issubset(uzly[d]):
                                mapa[(x + 1, y)] = b[0]
                                if len(b) > 1:
                                    mapa[(x, y - 1)] = b[1]
                             #   print(mapa)
                                uzly.pop(a)

                                break
                            elif  {b[0], mapa[(x-1, y )]}.issubset(uzly[d]):
                                if len(b) > 1:
                                    mapa[(x + 1, y)] = b[1]
                                mapa[(x, y - 1)] = b[0]
                            #    print(mapa)
                                uzly.pop(a)

                                break
                            elif len(b) > 1 and {b[1], mapa[(x, y + 1)]}.issubset(uzly[d]):
                                if  len(b) > 1:
                                    mapa[(x + 1, y)] = b[1]
                                mapa[(x, y - 1)] = b[0]
                               # print(mapa)
                                uzly.pop(a)

                                break


                if -20 <= x <= 20 and -20 <= y <= 20 :
                    mapuj(x,y)
                break


mapuj(0,0)


print(len(mapa),mapa)

keys = [key for key, val in mapa.items() if val == "1"]
print(keys)
keys = [key for key, val in mapa.items() if val == "2"]
print(keys)
keys = [key for key, val in mapa.items() if val == "3"]
print(keys)
keys = [key for key, val in mapa.items() if val == "2026"]
print(keys)

#otocenie mapy podla zadania prebehlo v exceli
#print(len(uzly),uzly)
"""
for i in range(-20,21):
    for j in range(-20,21):
        if (i,j) in 
"""