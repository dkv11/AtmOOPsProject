class Atm:
    def __init__(self):
        self.atm_pin = ''
        self.balance = 0
        self.menu()
    
    def menu(self):
        while True:
            user_input= input('''
            Hi How can i help you?
                              
            1) Press 1 for creating PIN.
            2) Press 2 for changing the PIN.
            3) Press 3 for add balance.
            4) Press 4 for withdraw.
            5) Press 5 for exit 
                              ''')
            
            if user_input == '1':
                self.create_pin()
            elif user_input == '2':
                self.change_pin()
            elif user_input == '3':
                self.add_balance()
            elif user_input == '4':
                self.withdraw()
            elif user_input == '5':
                print("Thank you for using our ATM!")
                break
            else:
                print("Invalid option, please try again.")
    
    def create_pin(self):
        self.atm_pin= input("Enter Pin")
        print("Your PIN is generated.")

    def change_pin(self):
        old_pin = input('Enter your Old PIN')

        if old_pin == self.atm_pin:
            self.atm_pin = input("Enter new PIN")
            print("Atm pin changed")
        else:
            print("Old pin is wrong")

    def add_balance(self):
        pin = input('Enter your PIN')

        if pin == self.atm_pin:
            balance = int(input("Enter balance to add"))
            self.balance += balance
            print("Balance added and your new balance is :" ,self.balance)
        else:
            print("pin is wrong")
    
    def withdraw(self):
        pin = input('Enter your PIN')

        if pin == self.atm_pin:
            balance = int(input("Enter balance to withdraw"))
            if balance <= self.balance:
                self.balance -= balance
                print("Balance withdrawl and your new balance is :" ,self.balance)
            else:
                print("Greeb admi")
        else:
            print("pin is wrong")


        

obj = Atm()