import configuration
import requests
import data

def post_products_kits(products_ids):
    return requests.post(configuration.URL_SERVICE + configuration.PRODUCTS_KITS_PATH,
                         json=products_ids,
                         headers=data.headers)

def post_new_user(user_body):
    full_url = configuration.URL_SERVICE + configuration.CREATE_USER_PATH
    print(f"URL completa: {full_url}")
    print(f"Cuerpo de la solicitud: {user_body}")

    response = requests.post(full_url,
                             json=user_body,
                             headers=data.headers)

    print(f"Código de estado: {response.status_code}")
    print(f"Respuesta completa: {response.text}")
    return response

def get_users_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)

