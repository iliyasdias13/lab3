class StringHandler:
    def getString(this): #this eto parametr
        this.s = input()

    def printString(this):
        print(this.s.upper())
obj = StringHandler() #вызов обьекта
obj.getString()
obj.printString()