import requests
from datetime import datetime
import os

GENDER = "female"
WEIGHT_KG = 47.5
HEIGHT_CM = 155
AGE = 20

NUTRITIONIX_ENDPOINT="https://trackapi.nutritionix.com/v2/natural/exercise"
APP_ID=os.environ["APP_ID"]
API_KEY=os.getenv("API_KEY")
USERNAME=os.getenv("USERNAME")
PASSWORD=os.getenv("PASSWORD")
SHEETY_ENDPOINT=os.getenv("SHEETY_ENDPOINT")
TOKEN=os.getenv("TOKEN")

headers={
    'x-app-id': APP_ID,
    'x-app-key': API_KEY
}
exercise_text = input("Tell me which exercises you did: ")
nutritionix_parameters={
    "query": exercise_text,
    "gender":GENDER,
    "weight_kg":WEIGHT_KG,
    "height_cm":HEIGHT_CM,
    "age": AGE
}
sheety_headers={
    "Authorization": f"Bearer {TOKEN}"
}

nutritionix_response = requests.post(url=NUTRITIONIX_ENDPOINT,json=nutritionix_parameters, headers=headers)
result = nutritionix_response.json()
print(result)
for exercise in result['exercises']:
    sheety_parameters={
        "workout":{
            "date": datetime.now().strftime("%d/%m/%Y"),
            "time": datetime.now().strftime("%X"),
            "exercise": exercise['name'].title(),
            "duration": exercise['duration_min'],
            "calories":exercise['nf_calories'],
    }}

    # sheety_response=requests.post(url=SHEETY_ENDPOINT, json=sheety_parameters, auth=(USERNAME, PASSWORD))

    sheety_response = requests.post(url=SHEETY_ENDPOINT, json=sheety_parameters, headers=sheety_headers)
    print(sheety_response.text)
