import requests

url = "https://jsonplaceholder.typicode.com/todos/5"
odgovor = requests.get(url, timeout=10)

if odgovor.status_code == 200:
    podaci = odgovor.json()
    print("ID zadatka:", podaci["id"])
    print("Korisnik (userId):", podaci["userId"])
    print("Naslov:", podaci["title"])
    print("Završeno:", podaci["completed"])
else:
    print("Greška pri čitanju API-ja. Status kod:", odgovor.status_code)