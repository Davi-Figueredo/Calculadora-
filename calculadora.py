def menu_principal():
    print("""
        Master calculator
    """)
    print('1. Calculadora (+, -, *, /)')
    print('2. Funções adicionais da calculadora')
    print('3. Cálculos físicos')
    print('4. Cálculos químicos')
    print('5. Cálculos matemáticos')
    print('6. Gerador de senha')
    print('7. Sair')

def opcoes():

    opcao = input('Digite qual opção deseja escolher: ')

    if opcao == '1':
        print('calculadora')
    elif opcao == '2':
        print('funções')
    elif opcao == '3': 
        print('física')
    elif opcao == '4':
        print('química')
    elif opcao == '5':
        print('matemática')
    elif opcao == '6':
        print('gerar senha')
    elif opcao == '7':
        print('sair')
    else:
        print('opção inválida')

