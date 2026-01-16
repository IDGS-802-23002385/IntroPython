lista=[]
pares=[]
impares=[]
for i in range(0,20,1):
    print(str(i)+"-")
    n1=int(input("ingrese un numero numero: "))
    lista.append(n1)
    if n1%2==0:
        pares.append(n1)
    else:
        impares.append(n1)

lista.sort()
print("Lista ordenada: ",lista)
print("pares:",pares)
print("impares: ",impares)
lista2=lista
txt=""
count=0
vistos=[]
for numero in lista:
    if numero in vistos:
        continue
    for num in lista2:
        if num==numero:
            count+=1
    if count>1:
        print("{} - {}".format(numero,count))
    count=0
    vistos.append(numero)

