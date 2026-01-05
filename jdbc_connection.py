jdbc connectivity
#step1: connect to the database
connection = pymysql.connect(
    host ='localhost',
    user='root',
    password='root'
    database='test', #make sure this db exists
    cursorclass=pymysql.cursors.DictCursor
)

try:
    with connection.cursor() as cursor:
        #step2: create a table
    create_query = """
    CREATE TABLE IF NOT EXISTS employees(
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        department VARCHAR(100)
    );
    """
    cursor.execute (create_query)

    # step 3: insert data
    insert_query = "INSERT INTO employees(name, department) VALUES(%s, %s)"
    values = [("john", "IT"), ("ALICE","HR"),("bob", "FINANCE")]
    cursor.executemany(insert_query,values)
    connection.commit()
    
    
    #step 4 select data
    select_query ="SELECT * FROM employees"
    cursor.execute(select_query)
    result = cursor.fetchall()

    with open("employees_output.txt", "w") as f:
        for row in result:
            f.write(f"{row}\n")

finally:
    connection.close()

    