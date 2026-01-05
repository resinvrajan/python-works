file_path="file_opersation_tasks\\spotify\\spotify_data clean.csv"
fr=open(file_path,"r",encoding="utf-8")
import csv
reader=csv.DictReader(fr)
data=[row for row in reader]
track_names=[tn.get("track_name") for tn in data ]
# print(track_names[:5])
print("total row count",len(data))
unique_artist_names={n.get("artist_name") for n in data}
print(unique_artist_names)
count_explicit_songs=len([s for s in data if s.get("explicit")=="TRUE"])
print(count_explicit_songs)
populaity_50=[n.get("track_name") for n in data if int(n.get("artist_popularity"))>50]
print(populaity_50)
