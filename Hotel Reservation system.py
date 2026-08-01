#1st welcome
#2nd Select the type of hotel room from the available options
#3rd Show all the details of the room
#4th select the checkout option
#5th show the details of the types of payment methods accepted
#6th make code for different types of payments
#7th after payment show the room is booked and print reciept
            

class rooms:
    def __init__(self,type,price,cap,avail):
        self.roomtype=type
        self.price=price
        self.capacity=cap
        self.availibility=avail
        
    def room_info(self):
        print("Room Type :",self.roomtype)
        print("Price     :",self.price)
        print("Capacity  :",self.capacity)
        print("Available :",self.availibility)   


room1=rooms("Standard Room",2500,2,"Yes")
room2=rooms("Deluxe Room",4500,3,"Yes")
room3=rooms("Ensuite",6500,4,"Yes")    

class payment():
    def __init__(self):
        self.payment=None
    
    def makepayment(self):
        while True:
            print("*"*5,"Available Payment Options","*"*5)
            print("1. UPI")
            print("2. DEBIT/CREDIT CARD")
            print("3. NETBANKING")
            print("4. AMAZON PAY LATER")
            print(" ")
            x=int(input("Select the payment option--> "))
            if x==1:
                self.payment="UPI"
                upiid=input("Enter your UPI ID --> ")
                break
            elif x==2:
                self.payment="DEBIT/CREDIT CARD"
                cardNum=int(input("Enter your card number--> "))
                cardName=input("Enter name on your card--> ")
                cvv=int(input("Enter your 3-digit cvv--> "))
                break
            elif x==3:
                self.payment="NETBANKING"
                bankName=input("Enter your Bank name--> ")
                accNum=int(input("Enter your Bank Account number--> "))
                ifsCode=input("Enter your IFS Code --> ")
                break
            elif x==4:
                self.payment="AMAZON PAY LATER"
                amzId=input("Enter your Amazon Paylater ID --> ")
                break
            else:
                print("Invalid option selected. Please try again. ")            
            
pay=payment()
            
class booking(rooms,payment):
    def __init__(self):
        self.selectedroom=None
    def room_selection(self):    
        print("Enter '1' for Standard Room")
        print("Enter '2' for Deluxe Room")
        print("Enter '3' for Ensuite")
        choice=int(input("choice--> "))
        if choice==1:
            print("Here's your selected roomtype.")
            room1.room_info()
            print(" ")
            guest=int(input("Enter the number of guests to visit--> "))
            if guest<=2:
                pay.makepayment()
                print("Congratulations! Your 'Standard Room' is booked. Here's your Bill.")
                print(" ")
                print("*"*10,"BILL","*"*10)
                print("Room Type    : ",room1.roomtype)
                print("Price        : ",room1.price)
                print("Guests       : ",guest)
                print("Payment mode : ",pay.payment)
            else:
                print("The selected room doesn't have this much capacity.")
        elif choice==2:
            print("Here's your selected roomtype.")
            room2.room_info()
            guest=int(input("Enter the number of guests to visit--> "))
            if guest<=3:
                pay.makepayment()
                print("Congratulations! Your 'Deluxe Room' is booked. Here's your Bill.")
                print("*"*10,"BILL","*"*10)
                print("Room Type    : ",room2.roomtype)
                print("Price        : ",room2.price)
                print("Guests       : ",guest)
                print("Payment mode : ",pay.payment)
            else:
                print("The selected room doesn't have this much capacity.")
        elif choice==3:
            print("Here's your selected roomtype.")
            room3.room_info()
            guest=int(input("Enter the number of guests to visit--> "))
            if guest<=4:
                pay.makepayment()
                print("Congratulations! Your 'Ensuite' is booked. Here's your Bill.")
                print("*"*10,"BILL","*"*10)
                print("Room Type    : ",room3.roomtype)
                print("Price        : ",room3.price)
                print("Guests       : ",guest)
                print("Payment mode : ",pay.payment)
            else:
                print("The selected room doesn't have this much capacity.")
        else:
            print("Invalid choice.")
            
            
#master code  

print("*"*15,"Hotel Reservation System","*"*15)
print("  ")
print("1. View Available options.")
print("2. Book Room.")
print("3. Exit.")
print("  ")
a=int(input("Enter Choice: "))
b=booking()
if a==1:
    print(" ")
    room1.room_info()
    print(" ")
    room2.room_info()
    print(" ")
    room3.room_info()
    print(" ")
    print("1. Continue booking the room.")
    print("2. Exit.")
    c=int(input("Select the option you want to proceed with --> ")) 
    if c==1:
        b.room_selection()
        print("Thank you for interacting with us")
    else:
        print("Thank you for interacting with us")
elif a==2:
    b.room_selection()
    print("Thank you for interacting with us")
elif a==3:
    print("Thank you for interacting with us")