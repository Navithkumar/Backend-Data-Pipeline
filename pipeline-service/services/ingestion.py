import requests
from sqlalchemy.orm import Session
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def fetch_all():
    page = 1
    limit = 10
    all_data = []

    while True:
        r = requests.get(FLASK_URL, params={"page":page,"limit":limit})
        data = r.json()["data"]
        if not data:
            break
        all_data.extend(data)
        page += 1

    return all_data

def upsert(db:Session, records):
    count=0
    for r in records:
        obj=db.get(Customer,r["customer_id"])
        if obj:
            for k,v in r.items():
                setattr(obj,k,v)
        else:
            db.add(Customer(**r))
        count+=1
    db.commit()
    return count