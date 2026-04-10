from datetime import datetime
import time
todays_date = datetime(2026, 2 , 27)
todays_date = datetime.now()
 
todays_date = datetime.strptime("2026-04-12" , "%Y-%m-%d")
today_time = time.time()
print(todays_date)
print(todays_date.year)
print(todays_date.month)
print(todays_date.day)
print(datetime.fromtimestamp(today_time))
 
print(todays_date.strftime('%d-%m'))
 
 
date_of_birth = "30-07-1998"
 
date_of_birth = datetime.strptime( date_of_birth , "%d-%m-%Y")
print(f"your year of birth is {date_of_birth.year}")
print(date_of_birth.strftime('%b'))
 
# converting a string to a date
 
elvis_dob = "09-04-2004"
elvis_dob = datetime.strptime(elvis_dob , "%d-%m-%Y")
 
print(f"{elvis_dob.day} {elvis_dob.month} {elvis_dob.year} or {elvis_dob.strftime('%a %b %d %Y')} ")
 
# Age calculation
elvis = "09-04-2004"
kelvin = "30-07-1998"
elvis = datetime.strptime(elvis , "%d-%m-%Y")
kelvin = datetime.strptime(kelvin , "%d-%m-%Y")
 
year = elvis - kelvin
print(year.days / 365)