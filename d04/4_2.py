subor = open("4.txt","r")

retaz = [x.strip() for x in subor.read()]

retazce=["".join(retaz)]

print(retazce)

#roybgv

celkom = 0
for x in retazce:
    roznych = 0
    for i in "roybgv":
        if i in x:
            roznych += 1
    print(roznych)
    n = 1
    dasa = False
    while dasa == False and n <= len(x):
        podz=[]
        for i in range(0,len(x),n):
            podz.append(x[i:i+n])
        print(podz)
        pocty=set()
        for i in range(len(podz[0])):
            kolko=set()
            for y in podz:
                try:
                    if y[i]!="?":
                         kolko.add(y[i])
                except:
                    pass
            pocty.add(len(kolko))
        print(pocty)
        if pocty == {0,1} or pocty == {0} or pocty == {1}:
            print("vysledok:",n)
            celkom+=n
            dasa = True
        else:
            n += 1


print(celkom)