import sys
import time
import requests #requisições web - entrar em sites

#Beautiful Soup 4 BS4 pip install bs4


'''
requisicao = requests.get('https://solyd.com.br') #pegando informações com o get

#print(requisicao.status_code)

print(requisicao.text) #o código fonte do site foi mostrado aqui
'''

'''
try:
    requisicao = requests.get('https://solyd.com.br')
    print(requisicao.text)
except Exception as erro:
    print("Requisição deu erro.", erro)
'''

'''
texto = None

try:
    requisicao = requests.get('https://solyd.com.br')
    texto = requisicao.text
except Exception as erro:
    print("Requisição deu erro.", erro)

print(texto)
'''
#putsreq.com

cabecalho = {'User-agent': 'Windows 12',
             'Referer': 'https://google.com'}

meus_cookies = {'Ultima-visita': '10-10-2020'}

dados = {'username': 'miguel',
         'password': 'mi123123'}

texto = None

try:
    requisicao = requests.post('https://putsreq.com/bvVupdAn0nbIfjOy14AE',
                               headers=cabecalho,
                               cookies=meus_cookies,
                               data=dados)
    texto = requisicao.text
except Exception as erro:
    print("Requisição deu erro.", erro)

print(texto)