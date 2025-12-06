from service import TehranTrafficAnayizer
db_config={'dbname':'test',
             'user':'mahdi',
             'password':'MahdiAttarzade2002',
             'host':'localhost',
             'port':5432
            }

service=TehranTrafficAnayizer(db_config)
#a=service.get_shared_routes()
#print(a)
service.get_shared_routes()
for route in service.sorted_by_percentages():
   print(route)