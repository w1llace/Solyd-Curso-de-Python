class Cliente:
    def __init__(self,nome,cpf,idade):
        self.nome=nome
        self.cpf=cpf
        self.idade=idade

    def __str__(self): #modifica o print
        return "Nome: " + self.nome + "\nCPF: " + self.cpf + "\nIdade: " + str(self.idade) #idade é float então tem que converter