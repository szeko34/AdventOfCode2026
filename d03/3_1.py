subor = open("3a.txt","r")

mapa = []

for x in subor:
    riadok=[]
    for i in range(len(x)):
        if x[i] == '#':
            riadok.append(i)

    mapa.append(riadok)

print(mapa)

stvorcov = 0

for r in range(len(mapa)):
    if mapa[r] != []:
        for i in range(len(mapa[r])-1):
            for j in range(i+1,len(mapa[r])):
                if r+mapa[r][j]-mapa[r][i] < len(mapa):
                    print( mapa[r][i], mapa[r][j])
                    print(mapa[r],mapa[r+mapa[r][j]-mapa[r][i]], mapa[r][i], mapa[r][j])
                    if mapa[r][j] in mapa[r+mapa[r][j]-mapa[r][i]] and mapa[r][i] in mapa[r+mapa[r][j]-mapa[r][i]] :
                        stvorcov += 1
                        print("mam",stvorcov)

print(stvorcov)
