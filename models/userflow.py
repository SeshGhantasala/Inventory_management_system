#User WorkFlow
#from services.user_services import UserActions
from db_connection import DBConnection
from services.user_services import UserMain
from utils.user_menu import show_menu_user,show_user_actions

def user():
    opt = show_menu_user()
    if(opt=="1"):
        flag = True
        while flag:    
            Name = input("Enter Name: ")
            if len(Name)>3:
                flag = False
            else:
                print("Enter valid Name with more than 3 characters")
        flag = True
        while flag:
            Phone = input("Enter Phone number:")
            if len(Phone)==10 and Phone.isdigit():
                flag = False
            else:
                print("Enter valid Phone number with 10 digits")
                print()
        insert_user(Name, Phone)
           
    elif (opt=="2"):
        print("<----Exiting from the User login----->")
    else:
        print("!!!!Invalid option!!!")
        print("--Returning to User login----")
        user()

def insert_user(Name,Phone):
            db = DBConnection()
            con = db.connect()
            cursor = db.get_cursor()
            try:
                cursor.execute("insert into users(user_name,user_mobile) values(%s,%s)",(Name,Phone))
                con.commit()
                #print(f"User {Name} is Successfully added into users database")
                print(f"\t----Welcome {Name}-----")
                user_actions(Name)
            except Exception as e:
                print(f"Error inserting user: {e}")
            finally:
                cursor.close()
                db.close()

def user_actions(Name):
    action = UserMain(Name)
    while True:
        opt = show_user_actions()
        if opt == "1":
            #Add to Cart
            action.Add_item_cart()
        elif opt == "2":
            #Remove from Cart
            action.Remove_item_cart()
        elif opt == "3":
            #Modify Cart
            action.Modify_item_cart()
        elif opt == "4":
            #view Cart
            action.View_cart()
        elif opt == "5":
            #Billing
            action.Billing()
        elif opt == "6":
            #Exit
            print("----Exiting from User Menu----")
            break
        else:
            print("!!!!Invalid option!!!")
            print("--Returning to User Actions----")
