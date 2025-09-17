import requests as req
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

uri = input("Enter Your MongoDB URI: ").strip()
# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))
# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("✅ Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print('❌ ', e)

url = "https://aes.shenlu.me/api/v1/random"
db = client['data-api']
collection = db['species']

count = int(input('Number of species to add to you DB> ').strip())

inserted = 0
retries = 0
max_retries = count * 5

while inserted < count and retries < max_retries:
    res = req.get(url)
    if res.status_code == 200:
        data = res.json()

        if "id" in data:
            data["_id"] = data.pop("id")

        if collection.find_one({"_id": data["_id"]}):
            print(f"⚠️ {data['_id']} already exists, retrying...")
            retries += 1
            print("🔁 fetching another species")
            continue

        # Insert new species
        collection.insert_one(data)
        inserted += 1
        print(
            f"✅ Inserted {inserted}/{count}: {data['scientific_name']} ({data['_id']})")
    else:
        print(f"❌ Failed to fetch data. Status code: {res.status_code}")
        retries += 1

# Final report
if inserted < count:
    print(
        f"⚠️ Stopped early: inserted {inserted}/{count} species after {retries} retries.")
else:
    print(f"🎉 Done! Inserted {inserted} unique species into the DB.")
