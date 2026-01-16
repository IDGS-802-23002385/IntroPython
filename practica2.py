import os
def sumar(a,b):
    return a+b
def restar(a,b):
    return a-b
def multiplicar(a,b):
    return a*b
def dividir(a,b):
    return a/b

def main():
    opcion=0
    n1=0
    n2=0
    res=0
    while opcion!=5:
        print("Escoja la operacion a realizar:",
        "\n1- suma",
        "\n2-resta",
        "\n3-mult",
        "\n4-div",
        "\n5- salir")
        opcion=int(input("ingrese su eleccion: "))
        if(opcion<5):
            n1=int(input("ingrese el primer numero: "))
            n2=int(input("ingrese el segundo numero: "))
        if(opcion==1):
            res=sumar(n1,n2)
            print("resultado :",res)
            os.system("pause")
        if(opcion==2):
            res=restar(n1,n2)
            print("resultado :",res)
            os.system("pause")
        if(opcion==3):
            res=multiplicar(n1,n2)
            print("resultado :",res)
            os.system("pause")
        if(opcion==4):
            res=dividir(n1,n2)
            print("resultado :",res)
            os.system("pause")
        os.system("cls")

if __name__ == "__main__":
    main()