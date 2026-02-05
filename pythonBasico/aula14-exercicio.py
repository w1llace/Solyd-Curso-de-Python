import requests
import json

cidade = input('Escreva o nome da cidade: ')

#http://api.weatherapi.com/v1/current.json?key=58e9748f006c49beae7190225263101&q=&aqi=yes
url = 'http://api.weatherapi.com/v1/current.json'
params = {
    'key': '58e9748f006c49beae7190225263101',
    'q': cidade,
    'aqi': 'yes'
}

try:
    req = requests.get(url, params=params)
    req.raise_for_status()  # mostra erro HTTP real
    dados = req.json()
    
    nome_cidade = dados['location']['name']
    clima = dados['current']['condition']['text']

    print(f'Cidade: {nome_cidade}') #f de f-string (formatted string literal)
    print(f'Clima: {clima}')
except requests.exceptions.RequestException as erro:
    print('Erro na requisição:', erro)