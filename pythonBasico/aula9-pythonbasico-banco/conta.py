class Conta:
    def __init__(self,cliente,saldo,limite):
        self.cliente=cliente
        self.saldo=saldo
        self.limite= 0 - limite #o limite começa a partir do negativo

    def depositar(self,quant):
        if quant > 0:
            self.saldo += quant
            print("Foi depositado: ", quant)
        else:
            print("Erro no depósito")

    def consulta_saldo(self): #retorna o valor do saldo
        return self.saldo
    
    def sacar(self,quant):
        if self.saldo - quant < self.limite: #o saldo agora pode ir até o negativo, desde que não passe o limite
            print("Saldo insuficiente")
        else:
            self.saldo -= quant
            print("Foi sacado: ", quant)