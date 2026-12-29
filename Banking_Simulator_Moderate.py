#Banking system:

print("*"*10,"Welcome User","*"*10)

#Defining functions


#Check file function: Checks whether the file exist and appropriately handles a common error, "FileNotFound"

def check_file():
    try:
        with open("system.txt","r") as file:
            found=True
    except FileNotFoundError:
        print("File does not exist")
        print("Ensure the file is in the same folder and is named properly")
        return False
    else:
        return True
    
#Set Balance function: This function first checks whether the file exists or not, then prompts the user to enter a balance if the balance is not already set

def set_balance():

    found = check_file()
    if not found:
        return
    
    print()

    with open("system.txt","r") as file:
        content=file.read()

    if "balance:" in content.strip().lower():
        print("Balance is already set!")

    else:
        while True:
            try:
                balance=int(input("Enter the balance:"))
                if balance <0:
                         print("Please enter a positive integer or zero. The balance can not be negative.")
                         continue
            except ValueError:
                print("Invalid balance, Kindly enter an integer.")

            else:
                break

        
        with open("system.txt","w") as file:
            file.write(f"Balance:{balance}\n")
        
#Deposit Money Function: This function confirms whether the file exists or not and then uses a for loop to iterate through the content and adding all content except the "Balance:" to a list which is later used to overwrite the existing file with the deposited amount which is checked to not be 0 or lesser than 0. It also displays the updated balance.

def deposit_money():
    
    found = check_file()
    if not found:
        return

    with open("system.txt","r") as file:
        content=file.readlines()

    history=[]

    if not content:
        print("Set balance first!")
        return

    for line in content:
        if "balance:" not in line.strip().lower():
            history.append(line)

    with open("system.txt","r") as file:
        balancetxt=file.readline()

    txtandbalance=balancetxt.lower().strip().split(":")
    balance=int(txtandbalance[1])

    while True:
        try:
            deposit=int(input("Enter deposit:"))
            if deposit <= 0:
                print("Deposit can not be in negatives or be zero.")
                continue
        except ValueError:
            print("Enter a valid value which is a integer.")

        else:
            break

    with open("system.txt","w") as file:
        file.write(f"Balance:{balance+deposit}\n")

    with open("system.txt","a") as file:
        file.writelines(history)
        file.write(f"deposit:{deposit}\n")


#Withdraw Money Function: Similar to the deposit function, this function withdraws money instead by iterating individually through each line of the file and adding it to a list which is later used to overwrite existing content with the updated balance and new withdrawal input done by the user.     

def withdraw_money():
    
    found = check_file()
    if not found:
        return

    with open("system.txt","r") as file:
        content=file.readlines()

    history=[]

    if not content:
        print("Set balance first!")
        return

    for line in content:
        if "balance:" not in line.strip().lower():
            history.append(line)

    with open("system.txt","r") as file:
        balancetxt=file.readline()

    txtandbalance=balancetxt.lower().strip().split(":")
    balance=int(txtandbalance[1])

    while True:
        try:
            withdraw=int(input("Enter withdrawal amount:"))
            if withdraw <= 0 or balance-withdraw<0:
                print("Deposit can not be in negatives,zero or result in a negative integer.")
                continue
        except ValueError:
            print("Enter a valid value which is a integer.")

        else:
            break

    with open("system.txt","w") as file:
        file.write(f"Balance:{balance-withdraw}\n")

    with open("system.txt","a") as file:
        file.writelines(history)
        file.write(f"withdraw:{withdraw}\n")


#Check Balance Function: This function checks the current balance (using indexing) and prints it for the user.
        
def check_balance():
    found = check_file()
    if not found:
        return

    with open("system.txt","r") as file:
        txtbal=file.readline()

    txtandbal=txtbal.strip().split(":")
    balance=int(txtandbal[1])

    print(f"Balance: {balance}")


#View history function: view_history() reads the file and then prints it back to the user.
def view_history():
    found = check_file()
    if not found:
        return

    with open("system.txt","r") as file:
        content=file.read()

    print(content)


#Calculate Withdrawals Function: calc_withdrawals() calculates all the withdrawals based on the data saved in the file.
def calc_withdrawals():
    found = check_file()
    if not found:
        return

    with open("system.txt","r") as file:
        content=file.readlines()

    if not content:
        print("No available content")
        return

    ttl_with=0

    for line in content:
        if line.lower().strip() != "balance:" and "withdraw:" in line.lower().strip():
            txtamount=line.strip().lower().split(":")
            amount=int(txtamount[1])
            ttl_with+=amount

    print(f"Total Withdrawal Amount:{ttl_with}")


#Calculate Deposits Function: Calculates all deposits based on the data saved in the file.
def calc_deposit():
    found = check_file()
    if not found:
        return

    with open("system.txt","r") as file:
        content=file.readlines()

    if not content:
        print("No available content")
        return

    ttl_dep=0

    for line in content:
        if line.lower().strip() != "balance:" and "deposit:" in line.lower().strip():
            txtamount=line.strip().lower().split(":")
            amount=int(txtamount[1])
            ttl_dep+=amount

    print(f"Total Deposited Amount:{ttl_dep}")
            
            
#Main Loop

while True:

    #Main Menu
    print()
    print("-"*30)
    print("Enter 1 to set balance")
    print("Enter 2 to deposit money")
    print("Enter 3 to withdraw money")
    print("Enter 4 to check balance")
    print("Enter 5 to view history")
    print("Enter 6 to calculate total withdrawals")
    print("Enter 7 to calculate total deposits")
    print("Enter 8 to exit program")
    print()
    try:
        choice=int(input("Enter choice:"))
        print()
        if choice >8 or choice <1:
            print("Invalid choice! Choice must be between 1 and 8")
            continue

    except ValueError:
        print("Please enter a valid integer")
        continue

    #Considerations for each choice entered by the user and execute function accordingly. 
    if choice == 1:
        set_balance()

    elif choice ==2:
        deposit_money()

    elif choice == 3:
        withdraw_money()

    elif choice == 4:
        check_balance()

    elif choice == 5:
        view_history()

    elif choice == 6:
        calc_withdrawals()

    elif choice == 7:
        calc_deposit()

    elif choice == 8:

        #Print a goodbye message alongside final balance and transaction history using the previously created view_history() function
        print()
        print()
        print("Goodbye user")
        print()
        print("Final Balance and Transaction history:")
        print()
        view_history()
        print()
        print("*"*10,"Thank you!","*"*10)
        break
        

