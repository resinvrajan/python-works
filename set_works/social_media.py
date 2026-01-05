all_users={"sachin","dravid","laxman","ganguly","sreenath","zaheer","dhoni","yuvi","kaif"}
sachin_frnds={"dravid","laxman","ganguly"}
dhoni_frnds={"dravid","laxman","yuvi","kaif"}
suggesions=all_users.difference(sachin_frnds)
suggesions.remove("sachin")
print(suggesions)
mutual_frnds=sachin_frnds.intersection(dhoni_frnds)
print(mutual_frnds)