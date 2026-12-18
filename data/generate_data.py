ibrahim adam
	
21:04 (0 minutes ago)
	
	
to me
import json
from datetime import date, datetime

today = date.today()
now = datetime.now()

data = {
    "iso_date": str(today),
    "formatted_date": today.strftime("%d/%m/%Y"),
    "timestamp": now.strftime("%Y-%m-%d %H:%M:%S")
}

# Save output to data/output.json
with open("data/output.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

