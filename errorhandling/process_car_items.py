file_path="python-works\\errorhandling\\cart_items_100.csv"
fr=open(file_path,"r",encoding="utf-8")
import csv
reader=csv.DictReader(fr)
data=[row for row in reader]
order_summary={}
for o in data:
    title=o.get("title")
    qty=int(o.get("quantity",0))
    if title in order_summary:
        order_summary[title]+=qty
    else:
        order_summary[title]=qty
print(order_summary)

max_order=max(order_summary.values())
min_order=min(order_summary.values())
popular_item=[k for k,v in order_summary.items() if v==max_order]
cheapest_item=[k for k,v in order_summary.items() if v==min_order]
print(popular_item,cheapest_item)