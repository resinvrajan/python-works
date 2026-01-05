from mysql import connector


class Anime:
    def __init__(self):
        try:    
                self.connection= connector.connect(
                host="localhost",
                user="root",
                password="Password@123",
                database ="anime_db"
                )
                self.cursor=self.connection.cursor()


        except Exception as e:
            print(e)
        print("db connection ok")


    def insert_values(self,**kwargs):
      try:  
         col=""
         values=""
         for k,v in kwargs.items() :
              col+=k+","
              values+="%s"+","
         col=col.rstrip(",")                    
         values=values.rstrip(",")
         query= f"""insert into anime ({col}) values ({values})"""
         data = [ v for k,v in kwargs.items()]
         self.cursor.execute(query,data)
         self.connection.commit()
         print(f"record inserted sucessfully")
      except Exception as e:  
          print(e)
    def list_anime(self):
        try:
            query="select * from anime"
            self.cursor.execute(query)
            records = self.cursor.fetchall()
            for row in records:
                print(row)
            print(f"all anime listed")    
        except Exception as e:
            print(e)
    def retrieve_anime(self,id=None):
        try:
            query ="""select * from anime where id=%s"""
            data=(id,)
            self.cursor.execute(query,data)
            record=self.cursor.fetchone()
            print(f"record fetched on id ={id}")
            print(record)
        except Exception as e:
            print(e)              


    def delete_row_anime(self,id=None):
        try:
            query= "delete from anime where id =%s"
            data= (id,)
            self.cursor.execute(query,data)
            self.connection.commit()
        except Exception as e:
            print(e)
    def update_row_anime(self,id=None,**kwargs):
        place_holder=""
        try:
            for k,v in kwargs.items():
                place_holder+=k+"="+"%s"+","
            place_holder=place_holder.rstrip(",")


            query=f"update anime set {place_holder} where id={id}"
            data=[v for k,v in kwargs.items()]
            self.cursor.execute(query,data)
            self.connection.commit()
            print(f"Successfully updated ID: {id}")
        except Exception as e:
            print(e)














anime_instance=Anime()  


anime_instance.insert_values(title="One Piece", episodes=1080, rating=9)


anime_instance.insert_values(title="Bleach", episodes=366, rating=8)


anime_instance.insert_values(title="Attack on Titan", episodes=88, rating=9)
anime_instance.list_anime()
anime_instance.retrieve_anime(id=2)
anime_instance.delete_row_anime(id=2)
anime_instance.list_anime()
anime_instance.retrieve_anime(id=1)
anime_instance.update_row_anime(id=1,rating=10)
anime_instance.retrieve_anime(id=1)