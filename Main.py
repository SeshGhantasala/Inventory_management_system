# FRUIT STORE PROJECT WITH MYSQL
#Main module
#from db_connection import DBConnection
from utils.main_menu import show_inventory,show_menu
from models.ownerflow import owner
from models.userflow import user



def main():
    while True:
        show_inventory()
        choice = show_menu()
        if choice == "1":
            owner()
        elif choice == "2":
            user()

        elif choice == "3":
            print(" Thank you for using the store system!")
            #db.close()
            break
        else:
            print(" Invalid choice. Try again.")

  

if __name__ == "__main__":
    main()

