subor = open("6.txt","r")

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

cesta = uzly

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

