import requests
import json

URL = "http://localhost:8000/api/add/"


data = {
    'e_name':"Kartik Bhole",
    'email':"kartik@gmail.com",
    'mobile':9674325617,
    'city':"Mumbai"

}

json_data = json.dumps(data)
res = requests.post(url=URL, data=json_data)
mydata = res.json()
print(mydata)