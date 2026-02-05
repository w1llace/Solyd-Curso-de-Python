minha_lista = ['Miguel','João'] #LISTA (list)
#lista tem busca lenta

minha_tupla = ('Miguel','João') #TUPLA (tuple) não é mutavel

meu_dicionario = {'nome': 'Miguel', 'idade': 23} #Sempre tem uma CHAVE e um VALOR  #DICIONARIO (dict)
#dicionario tem busca instantanea

meu_conjunto = {'Miguel','Enzo'} #não adiciona itens repetidos, vai ser considerado apenas um, não tem ordem de indice também #CONJUNTO (set)
#conjunto tem busca instantanea

lista=[]
tupla=()
dicionario={} #OU dict()
conjunto=set()

exemploBaguncado = [(1,2), (3,4), (5,6), ({'João','Maria'},{'Gabriel'})] #Usando tuplas e conjuntos um dentro do outro

print(exemploBaguncado)