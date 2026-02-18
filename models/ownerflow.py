#Owner Class
from db_connection import DBConnection
from utils.owner_menu import show_menu_owner,show_owner_actions
from services.owner_services import OwnerMain

logins = {"sri":"1234"}

def owner():
    opt = show_menu_owner()
    if(opt=="1"):
        ownerlogin()
    elif(opt=="2"):
        print("<----Exiting from the Owner login----->")
    else:
        print("!!!!Invalid option!!!")
        print("--Returning to Owner login----")
        owner()

def ownerlogin():
    name=input("Enter username : ")
    pword=input("Enter password : ")
    for i in logins:
        if(i==name and logins[i]==pword):
            print("\t******Login Successful******")
            owner_actions()
    else:
        print("!!!!Invalid Credentials!!!!")
        owner()
        
def owner_actions():
    action = OwnerMain()
    while True:
        opt = show_owner_actions()
        if opt == "1":
            #Add Items
            action.add_items()
        elif opt == "2":
            #Remove Items
            action.remove_items()
        elif opt == "3":
            #Update Items
            action.update_items()
        elif opt == "4":
            #view Inventory
            action.view_inventory()
        elif opt == "5":
            #View User Details
            action.view_user_details()
        elif opt == "6":
            #View Report
            action.view_report()
        elif opt == "7":
            #Total Revenue
            action.total_revenue()
        elif opt == "8":
            #Itemized Profit
            action.itemized_profit()
        elif opt == "9":
            print("----Exiting from Owner Menu----")
            break
        else:
            print("!!!!Invalid option!!!")
            print("--Returning to Owner Actions----")
    
        
