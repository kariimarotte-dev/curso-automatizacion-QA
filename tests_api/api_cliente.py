import requests 

URL_BASE = "https://reqres.in/api/user"

HEADERS = {
    "X-API-KEY": "free_user_3EgbvengiF8M4nPNJuh6juEmpMU" 
}

def get_users():
    response = requests.get(URL_BASE,headers=HEADERS)

    if response.status_code == 200:
        print(response.json())
    else:
        print("Error")


get_users()