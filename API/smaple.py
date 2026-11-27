"""
API   -  Application programming interface
------------------------------------------

json

> communication between two application
> the application (client application) which request for a data to other application
> the second application (server application) accepts request and return a response

to fetch data 
-------------

> fakeapi
> json placeholder

pip install requests
"""
import requests
import json

url = "https://jsonplaceholder.typicode.com/todos"

respone = requests.get(url)
# print(respone)      # <Response [200]>  = status code

data = respone.json()
print(data)

file = open("C:/Users/Anakha/OneDrive/Desktop/EDA/API/data.json","w")
json.dump(data,file,indent=4,ensure_ascii= False)

