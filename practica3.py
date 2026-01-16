n1=int(input("ingrese un numero: "))
txt=""
for i in range(1,11,1):
    txt+="\n"+str(n1)+" x "+str(i)+" = "+str(n1*i)
print("la tabla de multiplicar del ",n1," es: ",txt)