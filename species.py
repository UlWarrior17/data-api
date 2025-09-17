import requests as req
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
uri = input("Enter Your MongoDB URI: ").strip()
# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))
# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

url = "https://aes.shenlu.me/api/v1/random"
db = client['data-api']
collection = db['species']

res = req.get(url)
if res.status_code == 200:
    data = res.json()
    if "id" in data:
        data["_id"] = data.pop("id")

    if collection.find_one({"_id": data["_id"]}):
        print(f"{data['_id']} already in {db.name}.{collection.name} collection")
    else:
        collection.insert_one(data)
        print(f"{data}\n✅ Inserted successfully")
else:
    print(f"❌ Failed to fetch data. Status code: {res.status_code}")
