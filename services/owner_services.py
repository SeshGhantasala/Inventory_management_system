#OWNER SERVICES CLASS

from db_connection import DBConnection

class OwnerMain:
    def __init__(self):
        self.con = None
        self.cursor = None

    def add_items(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            f_name = input("Enter the Fruit name: ")
            self.cursor.execute("select count(*) from inventory where f_name = %s",(f_name,))
            cnt = self.cursor.fetchone()[0]
            if cnt == 0:
                f_quant_kgs = int(input(f"Enter the Fruit {f_name} Quantity in kgs: "))
                f_sell_p = int(input(f"Enter the selling Price of fruit {f_name} per kg: "))
                f_cost_p = int(input(f"Enter the cost Price of fruit {f_name} per kg: ")) 
                try:
                    self.cursor.execute("insert into inventory(f_name,f_quant_kgs,f_sell_p,f_cost_p)\
                                        values(%s,%s,%s,%s)",(f_name,f_quant_kgs,f_sell_p,f_cost_p))
                    self.con.commit()
                    print(f"Fruit {f_name} is Successfully added into inventory")
                except Exception as e:
                    print("Fruit is not Added to the Inventory",e)
            else:
                print(f"Fruit {f_name} already exists in the inventory")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()

    def remove_items(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor() 
        try:
            f_name =  input("Enter the Fruit name to remove from inventory: ")
            self.cursor.execute("select count(*) from inventory where f_name = %s",(f_name,))
            cnt = self.cursor.fetchone()[0]
            if cnt > 0:
                try:
                    self.cursor.execute("delete from inventory where f_name = %s",(f_name,))
                    self.con.commit()
                    print(f"Fruit {f_name} is Successfully removed from inventory")
                except Exception as e:
                    print("Fruit is not removed from the Inventory",e)
            else:
                print(f"Fruit {f_name} does not exists in the inventory")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()
    
    def update_items(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor() 
        try:
            f_name =  input("Enter the Fruit name to update in inventory: ")
            self.cursor.execute("select count(*) from inventory where f_name = %s",(f_name,))
            cnt = self.cursor.fetchone()[0]
            if cnt > 0:
                f_name_new = input(f"Enter the new fruit name to modify the old fruit {f_name}: ")
                f_quant_kgs = int(input(f"Enter the new Quantity in kgs for fruit {f_name}: "))
                f_sell_p = int(input(f"Enter the new selling Price per kg for fruit {f_name}: "))
                f_cost_p = int(input(f"Enter the new cost Price per kg for fruit {f_name}: ")) 
                try:
                    self.cursor.execute("update inventory set f_name=%s,f_quant_kgs=%s,f_sell_p=%s,f_cost_p=%s where f_name=%s",
                                        (f_name_new,f_quant_kgs,f_sell_p,f_cost_p,f_name))
                    self.con.commit()
                    print(f"Fruit {f_name} is Successfully updated in inventory")
                except Exception as e:
                    print("Fruit is not updated in the Inventory",e)
            else:
                print(f"Fruit {f_name} does not exists in the inventory")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()
    
    def view_inventory(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            self.cursor.execute("select * from Inventory")
            data = self.cursor.fetchall()
            print(f"{'Fruit_Id':<10}{'Fruits':<30}{'Quantity':<15}{'selling Price':<20}{"cost Price":<10}")
            print("-" * 85)
            for item in data:
                print(f"{item[0]:<10}{item[1]:<30}{item[2]:<15}{item[3]:<20}{item[4]:<10}")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()

    def view_user_details(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            self.cursor.execute("select count(*) from users")
            cnt = self.cursor.fetchone()[0]
            if cnt == 0:
                print("No users have registered yet.")
                return
            try:
                self.cursor.execute("select user_id,user_name,user_mobile,Bills_amount from users")
                data = self.cursor.fetchall()
                print(f"{'User_ID':<10}{'Username':<20}{'Mobile':<15}{'Bills Amount':<15}")
                print("-" * 85)
                for item in data:
                    print(f"{item[0]:<10}{item[1]:<20}{item[2]:<15}{item[3]:<15}")
            except Exception as e:
                print("Error fetching user details: ",e)
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()
    

    def view_report(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            self.cursor.execute("select count(*) from revenue")
            cnt = self.cursor.fetchone()[0]
            if cnt == 0:
                print("No sales records found.")
                return
            try:
                self.cursor.execute("select r.repo_id, i.f_name, r.f_revenue, r.f_profit from revenue r join inventory i on r.repo_id = i.f_id")
                data = self.cursor.fetchall()
                print(f"{'Report_ID':<10}{'Fruit Name':<30}{'Revenue':<15}{'Profit':<15}")
                print("-" * 85)
                for item in data:
                    print(f"{item[0]:<10}{item[1]:<30}{item[2]:<15}{item[3]:<15}")
            except Exception as e:
                print("Error fetching sales report: ",e)
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()
    
    
    def total_revenue(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            self.cursor.execute("select sum(f_revenue), sum(f_profit) from revenue")
            data = self.cursor.fetchone()
            total_revenue = data[0] if data[0] is not None else 0
            total_profit = data[1] if data[1] is not None else 0
            print(f"Total Revenue: {total_revenue}")
            print(f"Total Profit: {total_profit}")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()
    
    def itemized_profit(self):
        db = DBConnection()
        self.con = db.connect()
        self.cursor = db.get_cursor()
        try:
            self.cursor.execute("with profit_data as (select i.f_name, r.f_profit from revenue r join inventory i on r.repo_id = i.f_id) select f_name, sum(f_profit) as total_profit from profit_data group by f_name")
            data = self.cursor.fetchall()
            print(f"{'Fruit Name':<30}{'Profit':<15}")
            print("-" * 45)
            for item in data:
                print(f"{item[0]:<30}{item[1]:<15}")
        except Exception as e:
            print("Code has an issue: ",e)
        finally:
            self.cursor.close()
            db.close()


            
        
    