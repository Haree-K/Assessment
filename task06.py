def check_pin(pin):
    if pin == 12345:
        return True
    else:
        return False

def bank_action(action , pin):
    result=check_pin(pin)
    if result:
        if action == "balance":
            print("Bank account balance")
        elif action == "withdraw":
            print("Successfully Withdraw ")
    else:
        print("incorrect pin ,access denied")

pin=int(input("enter pin: "))
action=input("enter action:(balance,withdraw) ")
bank_action(action, pin)