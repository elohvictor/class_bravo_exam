import exam_functions

print("1 :Check Balance")
print("2 :Withdraw Cash")
print("3 :Transfer Money")
print("4 :Deposit Money")
print("5 :Exit")
default_pin =1234            
balance = 5000

option = int(input("Enter an option :"))
if option == 1:
    print("Check Balance")
    pin = input("Enter pin (min 4 chars) :")
    if exam_functions.validatePinLength(pin) == True and exam_functions.validatePin(pin) == True:
        print(f"available balance = {balance}")
    else:
        print("Incorrect pin")
if option == 2:
    print("Withdraw Cash")
    amount = int(input("Enter amount:"))
    if exam_functions.debitAmount(amount)!= True:
        print("Insufficient Funds")
    else:
        pin = input("Enter pin (min 4 chars) :")
        if exam_functions.validatePinLength(pin) == True and exam_functions.validatePin(pin) == True:
            print("Operation successful")
            print(f"amount withdrawn = {amount}")
            print(f"available balance = {exam_functions.balanceAfterDebit(amount)}")
        else:
            print("Incorrect pin")
if option == 3:
    print("Transfer Cash")
    recipientAccountNumber = input("Enter account number (min 10 chars) :")
    if exam_functions.validateAccountNumberLength(recipientAccountNumber) == False:
        print("Invalid Account Number")
    amount = int(input("Enter amount:"))
    if exam_functions.debitAmount(amount)!= True:
        print("Insufficient funds")
    else:
        pin = input("Enter pin (min 4 chars) :")
        if exam_functions.validatePinLength(pin) == True and exam_functions.validatePin(pin) == True:
            print("Operation successful")
            print(f"{amount} was transfered to account number: {recipientAccountNumber} ")
            print(f"available balance = {exam_functions.balanceAfterDebit(amount)}")    
        else:
            print("Failure")
if option == 4:
    print("Deposite Money")
    amount = int(input("Enter amount:"))
    if amount < 1:
        print("amount must be greater than",amount)
    else:
        print("Operation successful")
        print(f"available balance = {exam_functions.balanceAfterCredit(amount)}")
if option == 5:
    print("Exit")
    

#4b
Class_B = {
    "Student1" : {
        "Name" : "Glory",
        "Age" : 18,
        "Major" : "UI/UX",
        "Gender" : "Female"
    },
    "Student2" : {
        "Name" : "Emmanuel",
        "Age" : 15,
        "Major" : "PYTHON",
        "Gender" : "Male"
    },
    "Student3" : {
        "Name" : "Precious",
        "Age" : 19,
        "Major" : "JAVASCRIPT",
        "Gender" : "Male"
    },
    "Student4" : {
        "Name" : "Joshua",
        "Age" : 20,
        "Major" : "GRAPHICS DESIGN",
        "Gender" : "Male"
    },
}
print(Class_B["Student1"]["Name"])
print(Class_B["Student1"]["Age"])
print(Class_B["Student4"])
Class_B["Student1"]["N/A"] = 8122468182
Class_B["Student2"]["N/A"] = 9034571267
Class_B["Student3"]["N/A"] = 7052378381
Class_B["Student4"]["N/A"] = 9172749828
Class_B["Student1"]["Age"] = 58
Class_B["Student2"]["Major"] = "HTML"
Class_B["Student3"]["Gender"] = "Female"
del Class_B["Student2"]
Class_B["Student4"].pop("Age")
print(Class_B)