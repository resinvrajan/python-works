from mysql import connector
connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="tripwisedb"
)
cursor=connection.cursor()
query="""
insert into user(name,email,password) values(%s,%s,%s)
"""

# data =("abin","abin@gamil.com","abin@123")
# cursor.execute(query,data)

data=[
    ("hari","hari@gamil.com","hari@123"),
    ("rishi","rishi@gamil.com","rishi@123"),
    ("yadhu","yadhu@gamil.com","yadhu@123"),
    ("madhu","madhu@gamil.com","madhu@123"),
    ("jayan","jayan@gamil.com","jayan@123")

]
cursor.executemany(query,data)

connection.commit()
print("query executed.....")
cursor.close
connection.close