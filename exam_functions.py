#5a
def footballGame(goalkeepersDiveDirection,shootersKickDirection):
    if goalkeepersDiveDirection == "right" and shootersKickDirection == "left":
        print("Goal!")
    if shootersKickDirection == "right" and goalkeepersDiveDirection == "left":
        print("Goal!")
    if goalkeepersDiveDirection == "right" and shootersKickDirection == "right":
        print("Saved!")
    if shootersKickDirection == "left" and goalkeepersDiveDirection == "left":
        print("Saved!")
    

#4a
def validatePinLength(pin):
    if len(pin) == 4:
        return True
    else:
        return False


def validatePin(pin,default_pin='1234'):
    if pin != default_pin:
        return False
    else:
        return True
    


def debitAmount(amount,balance=5000):
    if amount>balance:
        return False
    else:
        return True 
    
def balanceAfterDebit(amount,balance=5000):
    return balance-amount            


def validateAccountNumberLength(accountNumber):
    if len(accountNumber) == 10:
        return True
    else:
        return False
    
    
def balanceAfterCredit(amount,balance=5000):
    return balance+amount   


#1ai
def is_valid_email(email):
    if "@" and "." in email:
        return True
    else:
        return False
    


#2a
def is_palindrome(word):
    if word==word[::1]:
        return True
    else:
        return False
    