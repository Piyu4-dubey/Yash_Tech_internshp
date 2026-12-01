import pymysql

def mysqlconnect():
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        database='ecommerce_db'
    )
    return conn
    




def add_customer(customer_id,customer_name,email):
    conn=mysqlconnect()
    try:
        with conn.cursor() as cursor:
            sql = "INSERT INTO customers (customer_id,customer_name,email) VALUES (%s,%s,%s);"
            cursor.execute(sql,(customer_id,customer_name,email))
            
        conn.commit()
        print(f"customer {customer_name} added successfully")
    except Exception as e:
        conn.rollback()
        print(f"Error ading customer: {e}")
    finally :
        conn.close()
        
def get_customers():
    conn = mysqlconnect()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            sql = "SELECT * FROM customers;"
            cursor.execute(sql)
            result=cursor.fetchall()
            return result
    except Exception as e:
        print(f"Error fetching customers: {e}")
        return []
    finally:
        conn.close()
        
if __name__ == "__main__":
    add_customer(109,"Piyush_Dubey","peyush44dubey@mail.com")
    
users = get_customers()

print("\n-- customer details")
for customer in users:
    print("\n",customer)
    

    
    

             
    


