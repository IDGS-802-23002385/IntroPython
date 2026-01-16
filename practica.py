n1=int(input("ingrese el primer numero: "))
n2=int(input("ingrese el segundo numero: "))
count=0
amount=0
txt=""
while count!=n1:
    amount+=n2
    if txt=="":
        txt+=str(n1)
    else:
        txt+=("+")+str(n1)
    count+=1
print(txt,"=",amount)