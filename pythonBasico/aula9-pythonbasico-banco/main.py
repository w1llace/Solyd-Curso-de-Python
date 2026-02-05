from cliente import Cliente
from conta import Conta

cliente1 = Cliente('Miguel','123456789-10', 20)

#print(cliente1) #puxa todos os dados compactados transformados em string na classe cliente

conta_do_miguel = Conta(cliente1, 10.50, 1000)

print(conta_do_miguel.cliente.nome, conta_do_miguel.consulta_saldo()) #dentro da conta do miguel tem o cliente e dentro do cliente tem o nome Miguel

conta_do_miguel.depositar(1030)

print(conta_do_miguel.consulta_saldo())

conta_do_miguel.sacar(500)

print(conta_do_miguel.consulta_saldo())

conta_do_miguel.sacar(1000)

print(conta_do_miguel.consulta_saldo())