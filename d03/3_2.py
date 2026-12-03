subor = open("3.txt","r")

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

rotovane = 0
for r in range(len(mapa)):
   # print("riadok",r,mapa[r])
    if mapa[r] != []:
        for i in range(len(mapa[r])):
                for k in range(r+1,len(mapa)):
                    for x in mapa[k]:
                      #  print(r,i,k,"x",x)
                        if x > mapa[r][i]:
                          #  print("r",r,"m",mapa[r][i],"k",k,"x",x, "skok dolu",k+(x-mapa[r][i]),"skok dolava",r+(x-mapa[r][i]))
                            try:
                                if x-(k-r) in mapa[k+(x-mapa[r][i])] and mapa[r][i]-(k-r) in mapa[r+(x-mapa[r][i])]:
                                  #  print("stvorec")
                                    rotovane += 1
                            except:
                                pass




print(stvorcov+rotovane)
