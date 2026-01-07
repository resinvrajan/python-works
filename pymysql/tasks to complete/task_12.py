from mysql import connector
class StudentManagement:
    def __init__(self):
        try:
            self.connection=connector.connect(
                host="localhost",
                user="root",
                password="Password@123",
                database="class_db"
            )
            self.cursor=self.connection.cursor()
            print("connection is ok")
        except Exception as e:
            print(e)
    def create_table(self):
        try:
            query="""create table student_management(
            id int primary key auto_increment,
            name varchar(200) not null,
            age int not null,
            course varchar(200) not null
            )"""
            self.cursor.execute(query)
            self.connection.commit()
            print("table created")
        except Exception as e:
            print(e)
    def insert_table(self,**kwargs):
        try:
            columns=""
            values=""
            for k,v in kwargs.items():
                columns+=k+","
                values+="%s"+","
            columns=columns.rstrip(",")
            values=values.rstrip(",")
            query=f"""
                insert into student_management({columns}) values({values})
                """
            data=[v for k,v in kwargs.items()]
            self.cursor.execute(query,data)
            self.connection.commit()
            print("record insertd")
        except Exception as e:
            print(e)
    def read_table(self):
        try:
            query="select * from student_management"
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            for row in records:
                print(row)
        except Exception as e:
            print(e)
    def update_table(self,id,**kwargs):
        try:
            place_holder=""
            for k,v in kwargs.items():
                place_holder+=k+"="+"%s"+","
            place_holder=place_holder.rstrip(",")
            query=f"update student_management set {place_holder} where id={id}"
            data=[v for k,v in kwargs.items()]
            self.cursor.execute(query,data)
            self.connection.commit()
            print("updated")
        except Exception as e:
            print(e)
    def delete(self,id):
        try:
            query=" delete from student_management where id =%s"
            data=(id,)
            self.cursor.execute(query,data)
            self.connection.commit()
            print("deleted")
        except Exception as e:
            print(e)



student_instance=StudentManagement()
# student_instance.create_table()
# student_instance.insert_table(name="resin",age=24,course="data science")
# student_instance.insert_table(name="hari",age=24,course="data science")
student_instance.read_table()
# student_instance.update_table(2,name="hariharan",age=18)
# student_instance.delete(2)