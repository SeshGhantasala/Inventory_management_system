#Owner Menu
#owner_list = {}
def show_menu_owner():
    print("\t----Welcome Owner-----")
    print("\t---Available Options----")
    print("\t1.Login","\n\t2.Exit")
    return input("Enter your option: ")
    
def show_owner_actions():
    print("1.Add Items","2.Remove Items","3.Update Items",
          "4.View Inventory","5.View User Details","6.View Report",
          "7.Total Revenue","8.Itemized Profit","9.Exit",sep="\n")
    return input("Choose one option: ")

    
