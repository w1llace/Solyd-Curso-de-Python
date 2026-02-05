'''
frase = 'Oi, tudo bem?'

print(frase [0]) #começa de 0 pra cima
'''

'''
frase = 'Oi, tudo bem?'
lista_nomes = ['João','Maria','Miguel','Diego']

print(type(lista_nomes)) #vai mostrar o tipo list
print(lista_nomes [0]) #vai mostrar o nome na posição 0, ou seja, o João
print(lista_nomes) #vai mostrar a lista inteira
'''

'''
frase='Oi, tudo bem?'

print(frase [0:5]) #vai mostrar 'Oi, t' envia apenas os caracteres no intervalo de 0 a 5

print(frase [0:13:1]) #pulando de 1 em 1 caractere mantem todo o texto, é o default
print(frase [0:13:2]) #pulando de 2 em 2 vai pular informação
'''

'''
frase = 'Oi, tudo bem?'
lista_nomes = ['João','Maria','Miguel','Diego']

print(lista_nomes[-1]) #se contar no negativo vai mostrar os valores de trás para frente, ou seja, o nome vira diego
print(lista_nomes[::-1]) #vai mostrar tudo de trás para frente

#[caixa 1] onde começa, [caixa 2] onde termina, [caixa 3] o intervalo ou espaçamento para apresentar os valores

print(frase[::-1]) #frase de trás para frente
'''

'''
frase = 'Oi, tudo bem?'
lista_nomes = ['João','Maria','Miguel','Diego']
lista_nomes.append('Geralda')   #.append insere algo na lista, na ultima posição por padrão
lista_nomes.remove('João')  #.remove retira algo da lista
#lista_nomes.clear()    #.clear limpa a lista
lista_nomes.insert(0,'Jaqueline')   #adiciona de forma especifica, escolhendo o local

print(lista_nomes)
'''

'''
frase = 'Oi, tudo bem?'
lista_nomes = ['João','Maria','Miguel','Diego']

lista_nomes[0] = 'Robervania' #transformei o João em Robervania, substitui o valor da casa 0 por outro

print(lista_nomes)
'''

'''
lista_nomes = ['João','Maria','Miguel','Diego']


contador_miguel = lista_nomes.count('Miguel')   #.count me diz quantas vezes o valor se repete na lista

print(lista_nomes)
print(contador_miguel)
'''

'''
frase = 'Oi, tudo bem?'
lista_nomes = ['João','Maria','Miguel','Diego']

print(len(frase))
print(lista_nomes.pop()) #pop puxa e remove o ultimo valor da lista, é uma função de pilha
print(lista_nomes.pop())
print(lista_nomes)

'''

'''
frase = 'Oi, tudo bem?'
lista_nomes = ['João','Maria','Miguel','Diego']

print(frase.lower()) #deixou a frase inteira em minusculo na impressão

frase_separada = frase.split(',')
print(frase_separada)
'''