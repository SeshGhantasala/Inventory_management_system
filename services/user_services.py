#User Main Class Module
from db_connection import DBConnection
from utils.user_menu import show_payment_options

class UserMain:
    def __init__(self, Name):
        self.Name = Name
        self.con = None
        self.cursor = None

    def Add_item_cart(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            f_name = input("Enter the Fruit name to add to cart: ")
            self.cursor.execute("select count(*) from inventory where f_name = %s",(f_name,))
            cnt = self.cursor.fetchone()[0]
            if cnt > 0:
                self.cursor.execute("select f_id,f_quant_kgs,f_sell_p from inventory where f_name = %s",(f_name,))
                f_id,f_quant_kgs,f_sell_p = self.cursor.fetchone()
                buy_quant = int(input(f"Enter the Fruit {f_name} Quantity in kgs to add to cart: "))
                if buy_quant > f_quant_kgs: 
                    print(f"Only {f_quant_kgs} kgs available in inventory. Cannot add {buy_quant} kgs to cart.")
                    return
                else:
                    f_quant_kgs = buy_quant
                # Here you can add logic to insert into cart table
                price = f_quant_kgs * f_sell_p
                self.cursor.execute("select user_id from users where user_name = %s",(self.Name,))
                user_id = self.cursor.fetchone()[0]
                try:
                    self.cursor.execute("insert into cart(user_id, f_id, buy_quant, price) values(%s,%s,%s,%s)",(user_id,f_id,f_quant_kgs,price))
                    self.con.commit()
                    print(f"Fruit {f_name} with quantity {f_quant_kgs} kgs added to cart successfully.")
                except Exception as e:
                    print("Error adding item to cart: ",e)
            else:
                print(f"Fruit {f_name} does not exist in the inventory")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()


    def Remove_item_cart(self): 
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            f_name = input("Enter the Fruit name to remove from cart: ")
            self.cursor.execute("select f_id from inventory where f_name = %s",(f_name,))
            f_id = self.cursor.fetchone()[0]
            self.cursor.execute("select count(*) from cart where f_id = %s",(f_id,))
            cnt = self.cursor.fetchone()[0]
            if cnt > 0:
                try:
                    self.cursor.execute("select user_id from users where user_name = %s",(self.Name,))
                    user_id = self.cursor.fetchone()[0]
                    self.cursor.execute("delete from cart where user_id = %s and f_id = %s",(user_id,f_id))
                    self.con.commit()
                    print(f"Fruit {f_name} removed from cart successfully.")
                except Exception as e:
                    print("Error removing item from cart: ",e)
            else:
                print(f"Fruit {f_name} does not exist in the cart")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()
    
    def Modify_item_cart(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            f_name = input("Enter the Fruit name to modify in cart: ")
            self.cursor.execute("select f_id from inventory where f_name = %s",(f_name,))
            f_id = self.cursor.fetchone()[0]
            self.cursor.execute("select count(*) from cart where f_id = %s",(f_id,))
            cnt = self.cursor.fetchone()[0]
            if cnt > 0:
                new_quant = int(input(f"Enter the new Quantity in kgs for fruit {f_name} in cart: "))
                self.cursor.execute("select f_sell_p from inventory where f_id = %s",(f_id,))
                f_sell_p = self.cursor.fetchone()[0]
                new_price = new_quant * f_sell_p
                try:
                    self.cursor.execute("select user_id from users where user_name = %s",(self.Name,))
                    user_id = self.cursor.fetchone()[0]
                    self.cursor.execute("update cart set buy_quant = %s, price = %s where user_id = %s and f_id = %s",(new_quant,new_price,user_id,f_id))
                    self.con.commit()
                    print(f"Fruit {f_name} in cart updated successfully to new quantity {new_quant} kgs with price new price {new_price}.")
                except Exception as e:
                    print("Error updating item in cart: ",e)
            else:
                print(f"Fruit {f_name} does not exist in the cart")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()

    
    def Billing(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        total_amount = 0
        try:
            self.cursor.execute("select user_id from users where user_name = %s",(self.Name,))
            user_id = self.cursor.fetchone()[0]
            self.cursor.execute("select i.f_name, c.buy_quant, c.price from cart c join inventory i on c.f_id = i.f_id where c.user_id = %s",(user_id,))
            items = self.cursor.fetchall()
            print(f"----Billing Details for {self.Name}----")
            print(f"{'Fruit Name':<30}{'Quantity (kgs)':<20}{'Price':<10}")
            print("-" * 60)
            for item in items:
                f_name, buy_quant, price = item
                total_amount += price
                print(f"{f_name:<30}{buy_quant:<20}{price:<10}")
            print("-" * 60)
            print(f"{'Total Amount':<50}{total_amount:<10}")
            flag = True
            while flag:
                opt = show_payment_options()
                if opt == "1":
                    print("Payment successful!")
                    print("Thank you for shopping with us!")
                    #placing the Billing_price to user's total_bill in users table
                    self.cursor.execute("update users set Bills_amount = %s where user_id = %s",(total_amount,user_id))
                    self.con.commit()
                    #Adding each fruits revenue and profit in revenue table
                    self.cursor.execute("select user_id,f_id,buy_quant,price from cart where user_id = %s",(user_id,))
                    cart_items = self.cursor.fetchall()
                    for cart_item in cart_items:
                        u_id, f_id, buy_quant, price = cart_item
                        self.cursor.execute("select f_cost_p from inventory where f_id = %s",(f_id,))
                        f_cost_p = self.cursor.fetchone()[0]
                        total_cost = f_cost_p * buy_quant
                        profit = price - total_cost
                        try:
                            self.cursor.execute("insert into revenue(repo_id, f_revenue, f_profit, user_id) values(%s,%s,%s,%s)",(f_id,price,profit,u_id))
                            self.con.commit()
                        except Exception as e:
                            print("Error inserting into revenue: ",e)
                    # Clear the cart after billing
                    self.cursor.execute("delete from cart where user_id = %s",(user_id,))
                    self.con.commit()
                    flag = False
                elif opt == "2":
                    print("Payment cancelled.")
                    #clear the cart without billing
                    self.cursor.execute("delete from cart where user_id = %s",(user_id,))
                    self.con.commit()
                    #clear the user's total data who cancelled the billing
                    self.cursor.execute("delete from users where user_id = %s",(user_id,))
                    self.con.commit()
                    flag = False
                else:
                    print("Invalid option. Please try again.")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()
        

    def View_cart(self):   
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            self.cursor.execute("select user_id from users where user_name = %s",(self.Name,))
            user_id = self.cursor.fetchone()[0]
            self.cursor.execute("select i.f_name, c.buy_quant, c.price from cart c join inventory i on c.f_id = i.f_id where c.user_id = %s",(user_id,))
            items = self.cursor.fetchall()
            print(f"----Cart Details for {self.Name}----")
            print(f"{'Fruit Name':<30}{'Quantity (kgs)':<20}{'Price':<10}")
            print("-" * 60)
            for item in items:
                f_name, buy_quant, price = item
                print(f"{f_name:<30}{buy_quant:<20}{price:<10}")
            print("-" * 60)
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()