import json

python_data = {
    'name':"Python", 'author':"Kartik", 'mob':9844444433
}

json_data = json.dumps(python_data)
print(json_data)