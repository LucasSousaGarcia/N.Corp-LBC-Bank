import os

clientes = [
    ("48266-0", "Vergilius", 48762.00),
    ("24133-0", "Charon", 10000.00),
    ("48290-1", "Yi Sang", 9352.00),
    ("48290-2", "Faust", 7593.00),
    ("48290-3", "Don Quixote", 6981.00),
    ("48290-4", "Ryōshū", 7119.00),
    ("48290-6", "Hong Lu", 1000000.00),
    ("48290-7", "Heathcliff", 1.00),
    ("48290-8", "Ishmael", 6420.00),
    ("48290-9", "Rodion", 8972.00),
    ("48290-10", "Dante", 7628.00),
    ("48290-11", "Sinclair", 12983.00),
    ("48290-12", "Outis", 9120.00),
    ("48290-13", "Gregor", 5999.00),
    ("98210-20", "Moses", 39821.00),
    ("89012-20", "Erza", 17987.00),
    ("02918-20", "Vespa", 45981.00),
    ("18902-20", "Aeng-du", 13281.00),
    ("21809-20", "Bamboo-hatted Kim", 17092.00),
    ("13233-30", "Hohenheim", 29103.00),
    ("26466-30", "Alyssa", 25012.00),
    ("39699-30", "Marton", 17129.00),
    ("62937-40", "Jamila", 34203.00)
    ]

def mostrar_lista_de_contas(lista_de_contas):
    for i, conta in enumerate(lista_de_contas):
        print("{} - Número da Conta:{} || {} || R$ {} disponíveis".format(i, conta[0], conta[1], conta[2]))

def encontrar_cliente(conta):
    for i, cliente in enumerate(clientes):
        if conta == cliente[0]:
            return i  
    return None

def ler_opcao(opcoes, prompt="Escolha uma opção: ") -> int:
    while True:
        s = input(prompt).strip()
        if not s:                       # string vazia
            print("Nenhum valor digitado; tente novamente.")
            continue
        if s not in opcoes:
            print("Valor fora das opções válidas; tente novamente.")
            continue
        try:
            return int(s)
        except ValueError:               # caracteres não numéricos
            print(f"'{s}' não é um inteiro válido.")

while True:
    os.system("cls")
    print("=============================================================")
    print("Bem-vindo ao Limbus Company Bank")
    print("Meu nome é Meursault, e irei atendé-lo hoje")
    print("=============================================================")
    print("O que o senhor ou senhora deseja fazer?")
    print("\n0 - Mostrar o saldo da sua conta | 1 - Creditar saldo | 2 - Sacar")
    op = ler_opcao(["0", "1", "2"])

    os.system("cls")

    if op == 0:
        mostrar_lista_de_contas(clientes)

    if op == 1:
        print("===============================")
        print("Digite o número da sua conta:")
        numerodaconta = input()
        posicao_cliente = -1
        while True:
            posicao_cliente = encontrar_cliente(numerodaconta)
            if posicao_cliente is None:
                print("Esta conta não foi encontrada. Digite novamente")
                numerodaconta = input()
            else: 
                break
        
        print("\nDigite a quantia que quer creditar:")
        credito = float(input())

        os.system("cls")

        print("O senhor(a) {} deseja adicionar {} reais em sua conta. O saldo atual em sua conta é de {}"
              .format(clientes[posicao_cliente][1], credito, clientes[posicao_cliente][2]))
        print("\n0 - Continuar | 1 - Sair")
        op = ler_opcao(["0", "1"])

        if op == 0:
            saldo_creditado = (clientes[posicao_cliente][0], clientes[posicao_cliente][1], clientes[posicao_cliente][2] + credito)
            del clientes[posicao_cliente]
            clientes.append(saldo_creditado)
            print("\nO senhor(a) atualizou o seu saldo. Seu saldo agora é de {}".format(saldo_creditado[2]))
    
    if op == 2:
        print("===============================")
        print("Digite o número da sua conta:")
        numerodaconta = input()
        posicao_cliente = -1
        while True:
            posicao_cliente = encontrar_cliente(numerodaconta)
            if posicao_cliente is None:
                print("Esta conta não foi encontrada. Digite novamente")
                numerodaconta = input()
            else: 
                break
        
        print("\nDigite a quantia que quer sacar:")
        debito = float(input())

        if debito <= clientes[posicao_cliente][2]:
            os.system("cls")

            print("O senhor(a) {} deseja sacar {} reais de sua conta. O saldo atual em sua conta é de {}"
            .format(clientes[posicao_cliente][1], debito, clientes[posicao_cliente][2]))
            print("\n0 - Continuar | 1 - Sair")
            op = ler_opcao(["0", "1"])

            if op == 0:
                saldo_creditado = (clientes[posicao_cliente][0], clientes[posicao_cliente][1], clientes[posicao_cliente][2] - debito)
                del clientes[posicao_cliente]
                clientes.append(saldo_creditado)
                print("\nO senhor(a) atualizou o seu saldo. Seu saldo agora é de {}".format(saldo_creditado[2]))
        else:
            print("O valor informado de saque exede o saldo da sua conta.")
            print("Digite 0 para retornar a tela inicial:")
            op = ler_opcao(["0"])

    print("\n==============================================")
    print("Digite 0 para CONTINUAR || Digite 1 para SAIR")
    if int(input()) == 1:
        break

    # Como formatar números em dinheiro