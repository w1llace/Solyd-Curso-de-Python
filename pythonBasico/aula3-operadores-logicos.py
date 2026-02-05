"""
var_verdade = True
var_falso = False

if var_verdade == True:
    print('Var verdade é verdadeiro!')
"""
    
# Comparações: == != > < >= <=
# Comperações: and or

"""
a = 2
b = 20

if a > b:
    print(a, 'é maior do que', b)
else:
    print(a, 'não é maior do que', b)
"""

"""
a = 50
b = 20

if a > b and 'abacaxi' == 'Melancia' or 2 == 2: #2 sempre sera igual a 2, abacaxi nao precisara ser igual melancia para o if funcionar
    print(a, 'é maior do que', b)
else:
    print('Não deu certo o if')
"""

"""
print('Menu:\n1 = Escreve Miguel\n2 = Escreve João\n3 = Escreve Maria')

opcao = input('Escolha uma opção:')

if opcao == '1':
    print('Miguel')
elif opcao == '2':
    print('João')
elif opcao == '3':
    print('Maria')
else:
    print('Opção invalida')
"""

"""
print(not True) #o not inverte o True para Não-True

idade = 50

if idade == 50:
    print('Você tem 50 anos.')
else:
    print('Você não tem 50 anos.')


if not idade == 50:  #if not idade = voce não tem 50 anos, pula pro else abaixo consequentemente
    print('Você não tem 50 anos.')
else:
    print('Você tem 50 anos.')
"""

'''
EXERCICIO:

Faça um programa que pergunte a idade, o peso e a altura de uma pessoa
e decide se ela está apta a ser do exercito

para entrar no exercito é preciso ter mais ou 18 anos, pesar mais ou 60kg e medir mais ou 1,70 metros
'''

"""
idade = int(input('Idade: ')) #apenas um input simples não permite transformar o valor recebido de string p ser feito a verificação no if
peso = float(input('Peso: '))
altura = float(input('Altura: '))

if idade >= 18 and peso >= 60 and altura >= 1.70:
    print('Você está apto para servir o exército')
else:
    print('Você NÃO está apto para servir o exército')
"""