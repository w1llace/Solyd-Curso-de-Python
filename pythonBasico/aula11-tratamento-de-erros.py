'''
try: #tudo que está dentro do TRY é algo que você tenta fazer, e se não conseguir você cria uma exceção com o EXCEPT
    a = 1200 / 0 #divisao por zero não efetua
except:
    print("Divisão por zero, não pode ser feito")
'''

'''
try:
    asadfs()
except ZeroDivisionError:
    print("Divisão por zero, não pode ser feito")
except NameError:
    print("Você digitou alguma coisa errada")
'''

import time

def abre_arquivo():
    try:
        arquivo = open('arquivodido.txt')
        return True
    except Exception as erro:
        print("Aconteceu algum erro: ", erro)
        return False

while not abre_arquivo(): #enquanto o abrir arquivo continuar retornando falso, ele vai continuar tentando abrir o arquivo
    print('Tentando abrir o arquivo')
    time.sleep(5) #com esse comando, vai tentar abrir a cada 5 segundos

print("Consegui abrir o arquivo")

#Sempre que for fazer alguma execução que possa dar erro, acessar algo externo, utilizar o try except