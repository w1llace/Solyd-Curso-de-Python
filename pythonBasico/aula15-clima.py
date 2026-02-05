import requests
import json

cidade = input("Escreva sua cidade: ")



requisicao = requests.get('https://api.openweathermap.org/data/2.5/weather?q='+cidade+'&appid=0963ae9e334c428c3219f81f2532554c')

tempo = json.loads(requisicao.text)

print('condição do tempo: ', tempo['weather'][0]['main'])
