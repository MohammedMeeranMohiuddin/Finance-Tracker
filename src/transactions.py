import datetime
import json
from pathlib import Path
from typing import Any

parent_dir = Path(__file__).resolve().parent.parent
data_file = parent_dir / "data" / "transactions.json"


def get_date_time(format_type="date"):
    raw_data = datetime.datetime.now()

    data = raw_data.replace(microsecond=0)

    if format_type == "date":
        loc_data = str(data.date())
        return loc_data
    elif format_type == "time":
        loc_data = str(data.time())
        return loc_data


def make_transaction_rec(name, amount):
    transaction = {
        "name": name,
        "amount": amount,
        "date": get_date_time("date"),
        "time": get_date_time("time"),
    }
    return transaction


def save_data(data: dict) -> None:
    with open(data_file, "w") as file:
        json.dump(data, file, indent=4)


def get_data() -> dict[str, Any]:

    try:

        with open(data_file, "r") as file:
            return json.load(file)
        
    except FileNotFoundError:
        return {
            'data' : None
        }


test_y = get_data()
print(test_y)
