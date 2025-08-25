import requests


url = "http://127.0.0.1:8000/proverbs/"

while True:
    proverb = input("Enter an African proverb:\n ")
    meaning = input("Enter its meaning:\n ")
    details = input("Enter additional proverb details(Optional press  enter to skip):\n")
    country = input("Enter African country of origin(Optional press  enter to skip):\n")

    data = {
        "proverb": proverb,
        "meaning": meaning,
        "details": details,
        "country": country
    }


    response = requests.post(url, json=data)
    data = response.json()
    print(f"Server Response:,{data}")

    cont = input("Continue? (y/n): ").lower().strip()
    if cont == "n":
        break
