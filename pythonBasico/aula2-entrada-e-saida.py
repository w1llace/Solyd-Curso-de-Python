"""

print("TEXTO")
print('TEXTO')

print('Hello World!\nSegundo Print')
print('Hello World!\tUsando o tab')
"""




"""
#entendendo variaveis
variavelNome = 'string-Miguel'
print(variavelNome)

#type mostra o tipo da variavel "str = string"
print(type(variavelNome))
"""




"""
nome='Miguel'
idade=23

tipo_nome=type(nome)
tipo_idade=type(idade)

print(nome)
print(idade)
print(tipo_nome)
print(tipo_idade)
"""




"""
#Miguel tem 23 anos, juntando tudo em uma unica variavel:
nome='Miguel'
idade=23
altura=1.80

#altura = 1.78 #sempre usar o ponto ao invez da virgula, tudo que tem virgula vira ponto
#dinheiro = 1500.50 #usar virgula para os centavos, por exemplo.


#concatenando com virgula
print(nome, 'tem', idade, 'anos e', altura, 'de altura')

#note que printando com + ao invez de virgula, é muito mais complexo, o python não faz as conversões automaticamente você
#precisa definir manualmente os valores das strings usadas, além de formatar o texto para dar o espaçamento da frase
print(nome + ' tem ' +str(idade) + ' anos e ' + str(altura) + ' de altura')

# a vantagem de concatenar utilizando + é que podemos atribuir o conteudo em outras variaveis
# por exemplo:
frase = (nome + ' tem ' +str(idade) + ' anos e ' + str(altura) + ' de altura')
print(frase)


#input só roda no terminal dedicado
nome = input('Escreva seu nome: ')
idade = input('Escreva sua idade: ')
altura = input('Escreva sua altura: ')

print(nome, 'tem', idade, 'anos e', altura, 'de altura.')
"""

"""
#executando uma calculadora
numero1=27
numero2=53
numero3=5

resultadoSoma=(numero1+numero2)
resultadoSubtracao=(numero1-numero2)
resultadoMultiplicacao=(numero1*numero2)
resultadoDivisao=(numero1/numero2)

resultado = (((numero1+numero2)/numero3) * 6)
resultadoAoQuadrado = resultado ** 2
raizQuadradaDoResultado = resultado ** (1/2)

print(resultadoSoma,resultadoSubtracao,resultadoMultiplicacao,resultadoDivisao)
print(resultado)
print(resultadoAoQuadrado)
print(raizQuadradaDoResultado)
"""

"""
EXERCICIO

Faça um formulario que pergunte:

nome
cpf
endereço
idade
altura
telefone

imprima em um relatorio organizado
"""

print("Formulario")
nome=input('Digite seu nome: ')
cpf=input('Digite seu CPF: ')
endereco=input('Digite seu endereço: ')
idade=input('Digite sua idade: ')
altura=input('Digite sua altura: ')
telefone=input('Digite seu telefone: ')

print('\n\nDADOS CADASTRADOS!! Por favor, verifique.\n\nNome:', nome,'\nCPF: ', cpf, '\nEndereço: ', endereco, '\nIdade: ', idade, '\nAltura: ', altura, '\nTelefone:', telefone)