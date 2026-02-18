
def show_menu_user():
    print("\t----Welcome User-----")
    print("\t---Available Options----")
    print("\t1.Proceed","\n\t2.Exit")
    return input("Enter your option: ")

def show_user_actions():
    print(" 1.Add Cart"," 2.Remove Cart"," 3.Modify Cart"," 4.View Cart"," 5.Billing"," 6.Exit",sep="\n")
    return input("Choose one option: ")

def show_payment_options():
    print("1.Payment Done","2.Cancel Payment",sep="\n")
    return input("Choose one option: ")