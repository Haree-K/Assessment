
def password_check(action, username= None , password=None):

    if action == "login":
        if username == "admin" and password == "1234":
            return True
        else:
            return False


    elif action == "download" :
        if password == "1111":
            return True
        else:
            return False

    elif action == "view":
        if password == "7777":
            return True
        else:
            return False


attempts = 3

while attempts > 0:

    print("1. Login")
    print("2. Download Document")
    print("3. View Statement")

    choice = input("Enter your choice: ").lower()

    if choice == "1" :
        username = input("Enter username: ")
        password = input("Enter password: ")
        result = password_check("login", username, password)

    elif choice == "2":
        password = input("Enter password to download: ")
        result = password_check("download", password=password)

    elif choice == "3":
        password = input("Enter password to view statement: ")
        result = password_check("view", password=password)

    else:
        print("Invalid choice!")
        continue

    if result:
        print("Verification successful!")
        break

    else:
        attempts -= 1
        print("Verification failed!")
        print("Attempts left:", attempts)

        if attempts == 0:
            print("Today's limit is over, continue tomorrow.")
