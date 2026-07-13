import sqlite3
conn = sqlite3.connect("students.db")
cursor = conn.cursor()
def searchs():
    print("\n")
    print("\n")
    print("to find any student detail...")
    o=int(input("enter student id:"))
    cursor.execute("SELECT * FROM students WHERE id=?",(o,))
    data = cursor.fetchone()
    if data:
        print(data)
    else:
        print("Student not found")
    a=input("write yes to search more and no to go back")
    if a=="yes":
        searchs()
    elif a=="no":
        menu()
    else:
        print("invalid choice...")

def views():
    print("\n")
    print("\n")
    print("record of all students...")
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    if data:
        for i in data:
            print(i)
    else:
        print("No student records found")
    a=input("write yes to go back:")
    if a=="yes":
        menu()
    else:
        print("invalid choice...")

def updates():
    print("\n")
    print("\n")
    print("Update Student Details")
    sid = int(input("Enter Student ID: "))
    cursor.execute("SELECT * FROM students WHERE id=?", (sid,))
    student = cursor.fetchone()
    if student is None:
        print("Student not found")
        return
    name = input("Enter New Name: ")
    father = input("Enter New Father Name: ")
    sem = int(input("Enter New Semester: "))
    course = input("Enter New Course: ")
    cursor.execute("""
        UPDATE students
        SET name=?, father_name=?, sem=?, course=?
        WHERE id=?
    """, (name, father, sem, course, sid))
    conn.commit()
    print("Student Updated Successfully")
    a=input("write yes to update more and no to go back")
    if a=="yes":
        updates()
    elif a=="no":
        menu()
    else:
        print("invalid choice...")

def deletes():
    print("\n")
    print("\n")
    print("to delete student detail...")
    d=int(input("enter id of student:"))
    cursor.execute("DELETE FROM students WHERE id=?",(d,))
    conn.commit()
    a=input("write yes to delete more and no to go back")
    if a=="yes":
        deletes()
    elif a=="no":
        menu()
    else:
        print("invalid choice...")

def adds():
    print("\n")
    print("\n")
    print("enter following student details...")
    nam=input("enter student name:")
    f=input("enter father's name:")
    s=int(input("enter sem:"))
    c=input("enter course:")
    cursor.execute("INSERT INTO students(name, father_name, sem, course) VALUES (?, ?, ?,?)",
                   (nam,f,s,c))
    conn.commit()
    print("add more or go back?")
    a=input("write yes to add more and no to go back")
    if a=="yes":
        adds()
    elif a=="no":
        menu()
    else:
        print("invalid choice...")

def login():
    print("\n")
    print("\n")
    print("To continue enter fllowing details....")
    na=input("name:")
    pa=input("password:")
    cursor.execute("SELECT * FROM users WHERE name=? AND password=?",
        (na, pa))
    if cursor.fetchone():
        print("Login Successful")
        menu()
    else:
        print("Invalid Username or Password")
    
def signin():
    print("\n")
    print("\n")
    print("welcome new user....")
    print("please provide following details...")
    n=input("name:")
    p=input("password:")
    cursor.execute("INSERT INTO users(name,password) values (?,?)",
                   (n,p))
    conn.commit()
    print("Account created successfully....")
    login()

def menu():
    print("\n")
    print("\n")
    print("select any option from below...")
    print("1. add Student")
    print("2. view Students")
    print("3. search Student")
    print("4. update Student")
    print("5. delete student")
    print("6. back")
    print("\n")
    take=input("what you want to do:")
    if (take=="1" or take=="add student"):
        adds()
    elif (take=="2" or take=="view students"):
        views()
    elif (take=="3" or take=="search student"):
        searchs()
    elif (take=="4" or take=="update student"):
        updates()
    elif (take=="5" or take=="delete student"):
        deletes()
    elif (take=="6" or take=="back"):
        welcome()
    else:
        print("invalid choice, try again")

def welcome():
    print("\n")
    print("\n")
    print("welcome.....")
    print("\n")
    print("select any one option from below...")
    print("1. login")
    print("2. signin")
    a=input("What you want to do:")
    if (a=="1" or a=="login"):
        login()
    elif (a=="2" or a=="signin"):
        signin()
    else:
        print("invalid choice, try again")
        welcome()

welcome()

'''cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    name TEXT NOT NULL,
    password TEXT
)
""")
conn.commit()
cursor.execute("INSERT INTO users(name, password) VALUES (?,?)",
               ("vaibhav", "vaibhav@123"))
conn.commit()
cursor.execute("INSERT INTO users(name, password) VALUES (?,?)",
               ("sneha", "sneha@987"))
conn.commit()
cursor.execute("INSERT INTO users(name, password) VALUES (?,?)",
               ("yashvi", "yashvi@2807"))
conn.commit()
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())


cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    father_name TEXT,
    sem INTEGER,
    course TEXT
)
""")
conn.commit()
cursor.execute("INSERT INTO students(id,name, father_name, sem, course) VALUES (?, ?, ?, ?,?)",
               (1007,"Garvit", "Mr.Vishnu Singh", 3, "B.Tech"))
conn.commit()
cursor.execute("SELECT * FROM students")
print(cursor.fetchall())'''
conn.close()