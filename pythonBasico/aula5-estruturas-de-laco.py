'''
nomes = ['Miguel','Marcelo','João','Julia']

for nome in nomes:
    print(nome)
'''

'''
i=0

while i<10:
    print('loop infinito', i)
'''

'''
lista_frutas = ['maça','pera','uva','abacaxi','goiaba']

contador=0

for fruta in lista_frutas: #se nao existisse o len, seria feito assim
    contador += 1

print(contador)
'''

'''
lista_frutas = ['maça','pera','uva','abacaxi','goiaba']

print(len(lista_frutas))
'''

'''
numero = 0

while True:
    print(numero)
    if numero == 20:
        break
    numero += 1

print('Saimos do while')
'''

'''
EXERCICIO

Faça um programa que leia a quantidade de pessoas que serao convidadas para uma festa
após isso  o programa perguntara o nome de todas as pessoas e colocar numa lista de convidados

após isso ira imprimir todos os nomes da lista
'''

'''
listaDeConvidados=[]

qtdPessoasDaFesta = int(input('Quantas pessoas virão a festa?'))

loopDeConvidados = 0

while loopDeConvidados < qtdPessoasDaFesta:

    convidado = input("Qual o nome do convidado? ")
    listaDeConvidados.append(convidado)

    loopDeConvidados=loopDeConvidados+1

print(listaDeConvidados)
'''