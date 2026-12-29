# Bank Acccount
# deposit money
# withdrawl money
# Details
# Update Details
# close Account
import json
import random
import string
from pathlib import Path 
class Bank:
    database = 'data.json'
    data = []
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such file exist")        
    except Exception as err:
        print(f"An exception occured as {err}")
    @staticmethod    
    def __update():
        with open(Bank.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k = 3)
        num = random.choices(string.digits,k = 3)
        spchar = random.choices("!@#$%^&*", k = 1)
        id = alpha + num + spchar
        random.shuffle(id)
        return"".join(id)


    def Createaccount(self):
        info = {
            "name" : input("Tell your name :- "),
            "age" : int(input("Tell your age :-")),
            "email": input("Tell your email :- "),
            "pin": int(input("Tell your 4 number pin :- ")),
            "accountNo." : Bank.__accountgenerate(),
            "balance" : 0,
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("Account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Note  down your account number")
            Bank.data.append(info)
            Bank.__update()   
    def depositmoney(self):
        accnumber = input("Tell your account number")
        pin = int(input("Tell your 4 digit pin number"))
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        if not userdata:
            print("No data is found")
        else:
            amount = int(input("How much you want to depoit"))
            if amount <= 0 or amount >=10000:

                print("The amount is too much you can deposit below 10000 and above 0")
            else: 
                userdata[0]['balance'] += amount
                Bank.__update()
                print("Amount deposited successfully")   

    def withdrawmoney(self):
        accnumber = input("Tell your account number")
        pin = int(input("Tell your 4 digit pin number"))
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        if not userdata:
            print("No data is found")
        else:
            amount = int(input("How much you want to withdraw"))
            if userdata[0]['balance'] < amount:
                print("You donot have that much money")        

                
            else: 
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("Amount withdrew successfully")

    def showdetails(self):
        accnumber = input("Tell your account number")
        pin = int(input("Tell your 4 digit pin number")) 
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        print("Your information are \n\n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    def updatedetails(self):
        accnumber = input("Tell your account number")
        pin = int(input("Tell your 4 digit pin number")) 
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("NO such user found")
        else:
            print("You cannot change the age and balance")
            newdata = {
                "name": input("Tell new name or press enter"),
                "email": input("Tell your new email or press enter"),
                "pin": input("Enter new Pin or press enter to skip"),
            }    
            if newdata["name"] == "":
                newdata["name"] = userdata[0]['name']

            if newdata["email"] == "":
                newdata["email"] = userdata[0]['email']

            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]['pin']

            newdata['age'] = userdata[0]['age']
            newdata['accountNo.'] = userdata[0]['accountNo.']
            newdata['balance'] = userdata[0]['balance']

            if type(newdata['pin']) == str:
                newdata['pin'] = newdata['pin']

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]
            Bank.__update()
            print("Details updated successfully")


        
user = Bank()    
print("Press 1 for creating an account")
print("Press 2 for Depositing the money in the bank")
print("Press 3 for withdraw the money")
print("Press 4 for details")
print("Press 5 for updating the details")
print("Press 6 for to close account")
check = int(input("Tell your response :- "))
if check == 1:
    user.Createaccount()

if check == 2:
    user.depositmoney()    

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()
