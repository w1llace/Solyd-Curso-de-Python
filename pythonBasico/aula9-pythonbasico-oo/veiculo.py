class Veiculo:

    def __init__(self,cor,rodas,marca,tanque): #o objeto passa ele mesmo para dentro com esse self"
        self.cor=cor
        self.rodas=rodas
        self.marca=marca
        self.tanque=tanque
    
    def abastecer(self, litros): #método abastecer
        self.tanque += litros #vai pegar o valor que ja tinha no tanque, e somar com o quanto abastecer
        