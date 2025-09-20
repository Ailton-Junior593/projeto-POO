from pessoa import Pessoa
from conta import Conta
from transferencia import Transferencia
from contacorrente import ContaCorrente
from contapoupanca import ContaPoupanca
from random import randint

while True:
  conta =  input('Deseja criar uma conta: S/N ')

  

  if conta == 'S':
    print('''
    Menu
    1 - Criar Conta Corrente
    2- Criar Conta Poupança
    3 - Sair
''')
    criar_conta = int(input('Digite uma das opçoes do Menu: '))

  elif criar_conta == 1:
    nome_completo = input('Digite o seu nome completo')
    data_nascimento = input('Digite a sua data de nascimento: (DD/MM/AAAA)')
    cpf = input('Digite o seu CPF: ')
    bandeira_cartao = 'Elo'
    instituicao_financeira = 'Itau'
    agencia = 256
    numero = randint(1000,9999)
    cc = Conta(nome_completo,data_nascimento,cpf,bandeira_cartao,instituicao_financeira,agencia,numero)
    
  elif criar_conta == 2:
    nome_completo = input('Digite o seu nome completo')
    data_nascimento = input('Digite a sua data de nascimento: (DD/MM/AAAA)')
    cpf = input('Digite o seu CPF: ')
    bandeira_cartao = 'Elo'
    instituicao_financeira = 'Itau'
    agencia = 256
    numero = randint(1000,9999)
    cp = Conta(nome_completo,data_nascimento,cpf,bandeira_cartao,instituicao_financeira, agencia,numero)

  elif criar_conta == 3:
    break

while True:
    op =  input('Deseja fazer algo na sua conta: S/N ')
    if op == 'S':
        
        op1 =  int(input('Conta Corrente 1 ou Conta Poupança 2 '))

        if op1 == 1:
            print('''
            Menu
            1 - Depositar
            2-  Sacar
            3 - Adicionar Credito
            4 - Transferir
            5 - Extrato de transferencia
            6 - Sair
        ''')
        op2 = int(input('Digite uma das opçoes do Menu: '))

        if op2 == 1:
            valor = float(input('Digite o valor que sera depositado: '))
            ContaCorrente.depositar(valor)
            
            
        elif op2 == 2:
            valor = float(input('Digite o valor que sera sacado: '))
            ContaCorrente.sacar(valor)

        elif op2 == 3:
            valor = float(input('Digite o valor de credito que sera adicionado: '))
            ContaCorrente.adicionar_credito(valor)
            
        elif  op2 == 4:
            valor = float(input('Digite o valor que sera transferido: '))
            conta = numero
            ContaCorrente.transferir(valor,conta)
            
        elif op2 == 5:
            ContaCorrente.extrato_tranferencias()

        elif op2 == 6:
            break
        
        if op1 == 2:
            print('''
            Menu
            1 - Depositar
            2-  Sacar
            3 - transferir
            4 - extrato de transferencias
            5 - saldo
            6 - Sair
        ''')
            op3 = int(input('Digite uma das opçoes do Menu: '))
        if op3 == 1:
            valor = float(input('Digite o valor que sera depositado: '))
            ContaPoupanca.depositar(valor)
            
            
        elif op3 == 2:
            valor = float(input('Digite o valor que sera sacado: '))
            ContaPoupanca.sacar(valor)

        elif  op3 == 4:
            valor = float(input('Digite o valor que sera transferido: '))
            conta = numero
            ContaCorrente.transferir(valor,conta)
            

       
        