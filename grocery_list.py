#Grocerry List Using OOps Concept
class Shop:
    def __init__(self,product,quantity,price):
        self.product=product
        self.quantity=quantity
        self.price=price
    def Calc(self):
        Total_Amount=int(self.price*self.quantity)
        print("Total amount of the prouct is:",Total_Amount)
        
G1=Shop("Sugar",2,80)
G2=Shop("turmeric",7,10)
print(G1.Calc())
print(G2.Calc())

        
