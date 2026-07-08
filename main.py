menu = '''\n
    [d] Depositar\n
    [s] Sacar\n
    [e] Extrato\n
    [q] Sair\n
'''

saldo = 0
extrato = ""
limite = 500
numero_saques = 0
LIMITE_SAQUE = 3

def depositar(saldo, extrato):
    valor = float(input("Digite o valor do depósito: "))

    if valor > 0:
        saldo += valor
        extrato += f"Depósito: +R${valor:.2f}\n"

        return saldo, extrato
    else:
        print("Operação não realizada. Digite um valor válido.")

def sacar(saldo, extrato, numero_saques):
    valor = float(input("Informe o valor do saque: "))

    if valor > saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif valor > limite:
        print("Operação falhou! O valor do saque excede o limite.")
    
    elif numero_saques >= LIMITE_SAQUE:
        print("Operação falhou! Número máximo de saques excedido.")
        
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R${valor:.2f}\n"
        numero_saques += 1

    else:
        print("Operação falhou! O valor informado é invalido")

def exibir_extrato(saldo, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R${saldo:.2f}")
    print("==========================================")

while True:
    opção = input(menu)

    if opção == "d":
        saldo, extrato = depositar(saldo, extrato)

    elif opção == "s":
        saldo, extrato, numero_saques = sacar(saldo, extrato, numero_saques)

    elif opção == "e":
        exibir_extrato(saldo, extrato)

    elif opção == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")