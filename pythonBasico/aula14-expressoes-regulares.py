#padrões de textos
#expressões regulares especificam esses padrões

'''
import re #a biblioteca python para utilizar o método

string_de_teste = 'O gato é bonito'

#vai funcionar porque gatO pode ser encontrado na string de teste
padrao = re.search(r'gato', string_de_teste) #o r antes das aspas transforma o conteúdo em RAW string, uma string crua

#vai dar erro porque gatA não pode ser encontrada na string de teste
padrao = re.search(r'gata', string_de_teste)

print(padrao.group())

#print(r"Oi pessoal\nSegunda linha") #o RAW string tirou o poder dos caracteres especiais
'''

'''
import re

string_de_teste = 'O gato é bonito'

padrao = re.search(r'gato', string_de_teste)

if padrao:
    print(padrao.group())
else:
    print('Padrão não encontrado.')
'''

'''
import re

string_de_teste = 'O gato é bonito'

#padrao = re.search(r'gat.', string_de_teste) #o . representa e equivale a QUALQUER caractere

if padrao:
    print(padrao.group())
else:
    print('Padrão não encontrado.')
'''

'''
import re

string_de_teste = 'O gato é bonito'

#padrao = re.search(r'\w\w\w\w', string_de_teste) #o \w representa e equivale a QUALQUER caractere do tipo palavra(word) de A a Z e underline
                                                 #ex: \w\w\w\w a primeira palavra de 4 letras consecutivas na string é "gato"

if padrao:
    print(padrao.group())
else:
    print('Padrão não encontrado.')
'''

'''
import re

string_de_teste = 'O gato, a gata, os gatinhos, os gatoes'

#padrao = re.findall(r'gat\w+', string_de_teste) #o w+ encontra na string quando se contem uma letra ou mais além do mencionado
#padrao = re.findall(r'gat\w*', string_de_teste) #o w* encontra na string quando se contem ZERO(nada) ou mais além do mencionado

if padrao:
    print(padrao) #não é mais necessario o group usando findall
else:
    print("Padrão não encontrado.")
'''

'''
import re

string_de_teste = 'O gato, a gata, os gatinhos, os gatoes'

#padrao = re.findall(r'[gat]+', string_de_teste)
#padrao = re.findall(r'[gat]+\w+', string_de_teste)

if padrao:
    print(padrao) #não é mais necessario o group usando findall
else:
    print("Padrão não encontrado.")
'''

import re
import requests

requisicao=requests.get('https://loucosporcoxinha.com.br/')

padrao = re.findall(r'[\w\.-]+@[\w-]+\.[\w\.-]+', requisicao.text) #vai procurar o endereço de email da pagina

if padrao:
    print(padrao)
else:
    print("Padrão não encontrado.")