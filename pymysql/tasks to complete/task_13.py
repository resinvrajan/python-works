from mysql import connector
class LibraryManagementSysytem:
    def __init__(self):
        try:
            self.connection=connector.connect(
                host="localhost",
                user="root",
                password="Password@123",
                database="class_db"
            )
            self.cursor=self.connection.cursor()
            print("connected")
        except Exception as e:
            print(e)
    def library_management(self):
        try:
            query="""
            create table library(
                id int primary key auto_increment,
                title varchar(200) not null,
                author varchar(200) not null,
                price int not null,
                quantity int 
                );

                """
            self.cursor.execute(query)
            print("created table successfully")
        except Exception as e:
            print(e)
    def insert(self,**kwargs):
        try:
            columns=""
            values=""
            for k,v in kwargs.items():
                columns+=k+","
                values+="%s"+","
            columns=columns.rstrip(",")
            values=values.rstrip(",")
            query=f"insert into library({columns}) values({values})"
            data=[v for k,v in kwargs.items()]
            self.cursor.execute(query,data)
            self.connection.commit()
            print("successfully inserted")
        except Exception as e:
            print(e)
    def show(self,id):
        try:
            query="select * from library where id=%s"
            data=(id,)
            self.cursor.execute(query,data)
            record=self.cursor.fetchone()
            print(record)
        except Exception as e:
            print(e)
    def show_all(self):
        try:
            query="select * from library "
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            for row in records:
                   print(row)
        except Exception as e:
            print(e)
    def update(self,id,**kwargs):
        try:
            place_holder=""
            for k,v in kwargs.items():
                place_holder+=k+"="+"%s"+","
            place_holder=place_holder.rstrip(",")
            query=f"update library set {place_holder} where id={id}"
            data=[v for k,v in kwargs.items()]
            self.cursor.execute(query,data)
            self.connection.commit()
        except Exception as e:
            print(e)
    def delete(self,id):
        try:
            query="delete from library where id=%s"
            data=(id,)
            self.cursor.execute(query,data)
            self.connection.commit()
        except Exception as e:
            print(e)
            


library_instance=LibraryManagementSysytem()
# library_instance.library_management()
# library_instance.insert(title="swapnam",author="resin",price=100,quantity=1)
# library_instance.show(1)
# library_instance.update(1,title="swapnam1",author="resinvrajan")
library_instance.show_all()
# library_instance.delete(2)
