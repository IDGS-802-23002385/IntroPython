class OperaBas:
    _num1=0
    __um2=0
    res=0
    def __init__(self):
        self.num1=0
        self.um2=1
    def suma(self):
        self.res=self.num1+self.um2
        print("La suma es: {}".format(self.res))
    def resta(self):
        self.res=self.num1-self.um2
        print("La suma es: {}".format(self.res))
    
    def main():
        obj=OperaBas()
        obj.suma()
    
    if __name__ == "__main__":
        main()