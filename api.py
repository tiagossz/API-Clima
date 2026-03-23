import requests
import pprint

api_key = "eaff9984ee2b4b5c8b9194952262303"
link = "http://api.weatherapi.com/v1/current.json"

cidade = input("Digite a cidade que você quer saber o tempo:")

parametros = {
    "key": api_key,
    "q": cidade,
    "lang": "pt"
}

resposta = requests.get(link, params=parametros)

if resposta.status_code == 200:
    dados = resposta.json()
    temp= dados['current']['temp_c']
    descricao = dados['current']['condition']['text']
    print(f'A temperatura é: {temp} \nO tempo está: {descricao}')
else:
    print ("Dados inválidos! Escreva o nome de uma cidade válido")
