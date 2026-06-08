import requests

URL_BASE = "https://reqres.in/api/login"

HEADERS = {
    "X-API-KEY": "free_user_3EgbvengiF8M4nPNJuh6juEmpMU" 
}

creds= {
    'email': 'eve.holt@reqres.in',
    'password': 'cityslicka'
}

def login_post():
    result = requests.post(URL_BASE,headers=HEADERS,json=creds )

#   print(result.status_code)
#    print(result.json())

#login_post()

    success = result.json()
    print(success["token"])

login_post()