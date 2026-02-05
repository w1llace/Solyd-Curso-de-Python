#API (Aplication Programing Interfaces), são as interfaces que se comunicam com outros programas

'''
import requests
import json #transforma json em objetos do python, dicionario...

requisicao = None

try:
    requisicao = requests.get('http://www.omdbapi.com/?i=tt3896198&apikey=4d6a707e')
except:
    print("Erro na conexão")
    exit()

dicionario = json.loads(requisicao.text)

#print(dicionario['Title']) #vai apresentar o nome do filme

print('Título:', dicionario['Title'])
print('Ano:', dicionario['Year'])
print('Diretor:', dicionario['Director'])
print('Atores:', dicionario['Actors'])
print('Nota:', dicionario['imdbRating'])
'''

import requests
import json #transforma json em objetos do python, dicionario...

def requisicao(titulo):
    try:
        req = requests.get('http://www.omdbapi.com/?i=tt3896198&apikey=4d6a707e') #só funciona guardiões porque a API esta limitada
        #req = requests.get('http://www.omdbapi.com/?i=tt3896198&apikey=4d6a707e' + titulo + '&type=movie') 
        #req = requests.get('http://img.omdbapi.com/?apikey=4d6a707e&')
        dicionario = json.loads(req.text)
        return dicionario
    except:
        print("Erro na conexão")
        return None
    
def printar_detalhes(filme):
    print('Título:', filme['Title'])
    print('Ano:', filme['Year'])
    print('Diretor:', filme['Director'])
    print('Atores:', filme['Actors'])
    print('Nota:', filme['imdbRating'])
    print('Premios:', filme['Awards'])
    print('Poster:', filme['Poster'])


sair = False #enquanto sair estiver falso ele vai rodar o programa
while not sair:
    op = input('Escreva o nome de um filme ou SAIR para fechar: ')

    if op == 'SAIR':
        sair=True
        print('Saindo...')
    else:
        filme = requisicao(op)
        if filme['Response'] == 'Falso':
            print('Filme não encontrado')
        else:
            printar_detalhes(filme)