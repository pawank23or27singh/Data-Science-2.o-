country=input()#add country name
visits=input()#number of visits
list_of_cities=eval(input())#list of cities
travel_log=[ #[{country:{'visits':int(visits),'cities':list_of_cities}}]   
    {
        "country":"France",
        "visits":12,
        "cities":["Paris","Lille","Dijon"]
    },
    {
        "country":"Germany",
        "visits":5,
        "cities":["Berlin","Hamburg","Stuttgart"]
    }
]
# code here
def add_new_country(name,times_visited,cities_visited):
    new_country={}
    new_country["visits"]=times_visited
    new_country["cities"]=cities_visited
    travel_log.append(new_country)

add_new_country(country,visits,list_of_cities)
print(f"I will been to{travel_log[2]['country']}{travel_log[2]['visits']}{travel_log[2]['cities']}")
print(f"my fav city was{travel_log[2]['cities'][0]}")
