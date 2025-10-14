class atm:
    def balance(self,initial_value,checkbalance,depositamount,debitamount ,exit):
        self.initial_value =10000
        print("welcome to atm  !!")
    pin = 1234
    initial_value = 10000
    print("welcome to atm  !!")
    pin = int(input("enter the pin:"))
    if pin==1234:
      print("correct pin ..")
    else :
     print(" wrong pin ..pls enter correct pin")
    choice = ("1.check balance, 2.deposit amount,3.debit amount ,4.exit")
    choice = [1,2,3,4]
    choice = int(input("enter your choice:"))
    if choice == 1:
     print("check balance")
     print(initial_value)
    
    elif choice == 2:
        print("deposit amount")
        depositamount = int(input("enter the amount to be deposited"))
        initial_value+=depositamount
        print("new balance :" , initial_value)
    elif choice == 3:
        print("debit amount")
        debitamount = int(input("enter the amount to be debited :"))
        initial_value-=debitamount
        print("new balance :",initial_value)

    elif choice == 4:
        print("exit")
    else :
        print("invalid attempts ....")
        