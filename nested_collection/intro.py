names=[
    ["suresh","ramesh"],
    ["ratheesh","sutheesh"],
    ["saran","kiran"]
]
print(names[1][1])
print(names[2][1])


lst={
    "kerala":["palakkad","thrissur","tvm","ekm"],
    "thamilnadu":["salem","coimbatore"]
}
print(lst["kerala"][0])

students=[
    ["resin",24,"datascience","chalissery","msc"],
    ["athul",22,"python","thrissur","bca"],
    ["adhi",18,"python","thrissur","plus two"]
    
]
for s in students:
    print(s[0],s[1],s[3])

vehicle=[
    {"name":"glamour","brand":"hero","price":100000,"model":2015,"color":"red","fuel_type":"p"},
    {"name":"gixer","brand":"suzuki","price":150000,"model":2005,"color":"black","fuel_type":"p"},
    {"name":"rc","brand":"ktm","price":300000,"model":2020,"color":"white","fuel_type":"p"},
    {"name":"duke","brand":"ktm","price":298000,"model":2024,"color":"orange","fuel_type":"p"},
    {"name":"hunter","brand":"royalenfield","price":200000,"model":2024,"color":"gray","fuel_type":"p"}
]

all_names=[n.get("name") for n in vehicle]
print(all_names)