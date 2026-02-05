import oauth2
import json
import pprint
import urllib.parse

consumer_key = ''
consumer_secret = ''

token_key = ''
token_secret = ''

consumer = oauth2.Consumer(consumer_key, consumer_secret)
token = oauth2.Token(token_key, token_secret)
cliente = oauth2.Client(consumer, token)


query=input("Pesquisa")
query_codificada = urllib.parse.quote(query, safe='') 
requisicao = cliente.request('' + query_codificada + '&lang=pt')

decodificar = requisicao[1].decode()

objeto = json.loads(decodificar)
tweets = objeto['statuses']


for tweet in tweets['statuses']:
    print(tweet['user']['screen_name'])
    print(tweet['text'])
    print()
