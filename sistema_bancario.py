menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "d":
        input_valor = float(input("Informe o valor do depósito: "))
        if input_valor > 0:
            saldo += input_valor
            extrato += f"\nDepósito R${input_valor:.2f}\n"
            print(f"Depósito de R${input_valor:.2f} efetuado com sucesso!")
        else:
            print("Não realizado deposito. Somente é possível com valores maiores que R$0.00")

    elif opcao == "s":
        input_saque = float(input("Insira o valor que desejar sacar: "))
        
        excedeu_saldo = input_saque > saldo
        excedeu_limite = input_saque > limite
        excedeu_saques = numero_saques >= LIMITE_SAQUES
        
        if excedeu_saldo:
            print("Você não possuí esse valor disponível para saque!")
        elif excedeu_limite:
            print("Limite para saque por operação é de R$500,00, não pode ser maior que esse valor")
        elif excedeu_saques:
            print("Você já efetuou a quantidade máxima de saques diários. Por favor, tente novamente amanhã!")
        elif input_saque > 0:
            saldo -= input_saque
            extrato += f"\nSaque de R${input_saque:.2f}\n"
            numero_saques += 1
            print(f"Saque de R${input_saque:.2f} efetuado com sucesso!")
        else:
            print("Opção falhou! Valor inválido!")

    elif opcao == "e":
        print("======== EXTRATO ========")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"Seu saldo atual é de R${saldo:.2f}")

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")