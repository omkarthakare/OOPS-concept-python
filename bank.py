class Bank:
    def __init__(self,ac_no,bal):
        self.ac_no = ac_no        # private ac thats why used self
        self.bal = bal          # private bal

    def deposit(self,amount):
        self.bal = bal + amount
        # return self.bal

    def get_bal(self):
        print("Balance =",self.bal)


    
# i/p - ac no and amount
ac_no = 1234
bal = 1000
amount = 3000

b1 = Bank(ac_no,bal)
b1.deposit(amount)
b1.get_bal()


