import requests

url = "https://jsonplaceholder.typicode.com/todos/1"
odgovor = requests.get(url, timeout=10)

print("Status kod:", odgovor.status_code)

podaci = odgovor.json()
print("JSON podaci:", podaci)
print("Naslov (title):", podaci["title"])
print("Zavrseno (completed):", podaci["completed"])