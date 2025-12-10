import datetime
now=datetime.datetime.now()
print(now)
today = datetime.date.today()
print(today)
d=datetime.date(2020, 5, 17)
print(d)    
print(d.strftime("%m/%d/%Y"))