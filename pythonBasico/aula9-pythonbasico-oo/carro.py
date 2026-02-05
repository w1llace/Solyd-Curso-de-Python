from veiculo import Veiculo

class Carro(Veiculo):
    #def __init__(self, cor, rodas, marca, tanque):
    def __init__(self, cor, marca, tanque):
        Veiculo.__init__(self,cor, 4, marca, tanque) #um carro "sempre" vai ter 4 rodas, então dá pra adaptar

    def abastecer(self, litros): #sobreposição do metodo abastecer, especificando apenas para carro
        if self.tanque + litros > 50:
            print("Erro: tanque com capacidade inferior")
        else:
            self.tanque += litros