# DB connection
# Employee Management System

import mysql.connector
db=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Hari@2004",
    database="sla"
)
if db.is_connected():
    print("connected")

cursor=db.cursor()

sql = "INSERT INTO Employee (id, name, age, dept) VALUES (%s, %s, %s, %s)"
values = (101, "Hari", 22, "IT")
cursor.execute(sql, values)
db.commit()
print("Employee inserted successfully!")

sql = "UPDATE Employee SET age = %s WHERE id = %s"
values = (23, 101)
cursor.execute(sql, values)
db.commit()
print("Employee updated successfully!")

sql = "DELETE FROM Employee WHERE id = %s"
values = (1,)
cursor.execute(sql, values)
db.commit()
print("Employee deleted successfully!")

cursor.execute("SELECT * FROM Employee")
result = cursor.fetchall()
for row in result:
    print(row)



# Multithreading

import threading
import time

def studying():
    print("Started Studying")
    time.sleep(1)
    print("Studying Completed")

def playing():
    print("Started Playing")
    time.sleep(1)
    print("Playing Completed")

def exercise():
    print("Started Exercise")
    time.sleep(1)
    print("Exercise Completed")

t1=threading.Thread(target=studying)
t2=threading.Thread(target=playing)
t3=threading.Thread(target=exercise)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

# three threads to simulate downloading three different files.
def downloading(files,duration):
    print(f"Started Downloading {files}")
    time.sleep(duration)
    print(f"{files} Downloading Completed")

d1=threading.Thread(target=downloading,args=("document.txt",1))
d2=threading.Thread(target=downloading,args=("video.mp4",3))
d3=threading.Thread(target=downloading,args=("audio.mp3",4))

d1.start()
d2.start()
d3.start()

d1.join()
d2.join()
d3.join()