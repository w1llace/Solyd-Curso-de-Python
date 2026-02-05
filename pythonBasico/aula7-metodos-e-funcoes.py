'''
def soma(numero1,numero2):
    resposta=numero1+numero2
    return resposta

variavelRetorno = soma(5,4)

print(variavelRetorno)
'''

'''
def imprime_oi():
    print('Oi')

#imprime_oi() #vai printar Oi no terminal

while True:     #vai printar Oi infinitamente
    imprime_oi()
'''

'''
def tem_sete_itens(argumento):

    if len(argumento)==7: #se o tamanho do argumento for igual a 7...
        return True
    else:
        return False

if tem_sete_itens('1234567'):
    print('realmente tem sete itens')
'''

'''
EXERCICIO

Escreva uma função que recebe um objeto de coleção e retorna o valor do maior numero dentro dessa coleção

Faça outra função que retorna o menor numero dessa coleção
'''

def maior(colecao):

    maiorItem = colecao[0] #o primeiro item será o zero, e como é o primeiro item, sempre será o maior de começo
                            #[0] da um ponto inicial para a coleção e atribui como o maior item

    for item in colecao:    #para o item na coleção, se o item for maior que o maior_item, o maior_item se torna o item
        if item > maiorItem:
            maiorItem = item
    return maiorItem

def menor(colecao):

    menorItem = colecao[0] #[0] da um ponto inicial para a coleção e atribui como o menor item

    for item in colecao:    #para o item na coleção, se o item for menor que o menor_item, o menor_item se torna o item
        if item < menorItem:
            menorItem = item
    return menorItem


print(menor([1,2,3,4,5,6,7,8,76,1265]))