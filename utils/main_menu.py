# Main_menu interface
from db_connection import DBConnection
def show_inventory():
    db = DBConnection()
    db.connect()
    print("***<--- Welcome To Fruits Store ---->***")
    print("<---Fruits,Quantity and Price for 1 kilogram--->")
    print(f"{'Fruits':<30}{'Quantity':<15}{'Price':<10}")
    print("-" * 55)
    cur = db.get_cursor()
    cur.execute("select f_name,f_quant_kgs,f_sell_p from inventory")
    data = cur.fetchall()
    #print(data)
    for item in data:
       print(f"{item[0]:<30}{item[1]:<15}{item[2]:<10}")
        #print(f"{item[0]}    {item[1]}    {item[1]}")
    print()    
    cur.close()
    db.close()
def show_menu():
    print(" 1.Owner"," 2.Customer"," 3.Exit",sep="\n")    
    return input("choose one option: ")
    
