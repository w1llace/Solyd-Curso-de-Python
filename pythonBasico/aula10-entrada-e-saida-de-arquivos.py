'''
#open('c:\\windows\\arquivo.txt') #usamos \\ para deixar claro que estamos usando UMA barra e não um caractere especial

open('arquivo.txt', 'w') #primeiro argumento: NOME DO ARQUIVO | segundo argumento: MODO DE ABERTURA DO ARQUIVO
                                                                #MODO DE ARQUIVO 'r': modo de leitura "read", vai abrir um
                                                                #arquivo existente e representa-lo
                                                                #MODO DE ARQUIVO 'w': modo de escrever "write", se o arquivo
                                                                # ainda não existir, ele vai criar do zero e se já existir ele vai apagar
                                                                # o arquivo e criar um novo
                                                                #MODO DE ARQUIVO 'r+': leitura de arquivo existente e escrita
                                                                #MODO DE ARQUIVO 'a': append, ele adiciona, não apaga arquivos, vai
                                                                #somando para o final do arquivo
                                                                #MODO DE ARQUIVO 'b': para abrir arquivos que não são de textos
'''

'''
arquivo = open('arquivo.txt', 'w') #abrindo no modo escrita, sobreescrevendo o arquivo

#arquivo.write('E ai pessoal, beleza?') #estou escrevendo no arquivo.txt por meio desse comando

for i in range(0,1001): #de 0 até mil
    arquivo.write(str(i)+"\n") #convertendo os valores para string, escreva no arquivo e pule uma linha a cada numero
'''

'''
arquivo = open('arquivo.txt', 'r') #abrindo no modo leitura

#print(arquivo.read()) #vai imprimir o texto no terminal

for linha in arquivo:
    print(linha)
'''

arquivo = open('pythonBasico\Screenshot_1.png','rb') #r = read (ou seja, abrir e ler) + b = arquivo que não é texto

print(arquivo.read())