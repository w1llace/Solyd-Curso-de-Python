import requests
import json
import datetime

'''


while True:
    requisicao = requests.get('https://api.promasters.net.br/cotacao/v1/valores')

    cotacao = json.loads(requisicao.text)

    print('#### COTAÇÂO ####', datetime.datetime.now())
    print('Dólar:', cotacao ['valores']['USD']['valor'])
    print('Euro:', cotacao ['valores']['EUR']['valor'])
    print('BTC:', cotacao ['valores']['BTC']['valor'])
    time.sleep(2)
'''

requisicao = requests.get('http://apilayer.net/api/live?access_key=042722bc7b7a2df5d6d71cfed42b61e9&currencies=EUR,BRL&source=USD&format=1')

cotacao = json.loads(requisicao.text)

print('### Cotação ###')
print(cotacao['quotes'])
