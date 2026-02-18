# DataBase connection
#import mysql.connector 

class DBConnection:
    def __init__(self):
        import mysql.connector as db
        self.db = db
        self.con = None
    def connect(self):
        try:
            self.con = self.db.connect(user ="root",password="pass@133#",
                                       host="localhost",database="fruit_store")
            if self.con.is_connected():
                print("connected to Mysql Databse")
                return self.con
        except Exception as e:
            print("Database connection Failed:",e)
        '''finally:
            self.con.close()
            if not self.con.is_connected():
                    print("connection just droped above")'''
    def get_cursor(self):
        try:
            if self.con and self.con.is_connected():
                return self.con.cursor(buffered=True)
            else:
                print("No active database connection")
                return None
        except Exception as e:
            print("Error getting cursor:",e)
            return None
            
    def close(self):
        try:
            if self.con and self.con.is_connected():
                self.con.close()
                print("Database connection closed")
        except Exception as e:
            print("Error closing connection:",e)
    #def commit(self)
#db1 = DBConnection()
#db1.connect()
#print(db1)
        

