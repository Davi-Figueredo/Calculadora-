import os
import random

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
        calculo_simples()
    elif opcao == '2':
        print('Funções')
    elif opcao == '3': 
        print('Física')
    elif opcao == '4':
        print('Química')
    elif opcao == '5':
        print('Matemática')
    elif opcao == '6':
        print('Gerar senha')
    elif opcao == '7':
        print('Sair')
    else:
        print('opção inválida')

def voltar_ao_menu_principal():
    main()

def calculo_simples():
    somar = lambda x, y: x + y
    subtracao = lambda x, y: x - y
    multiplicacao = lambda x, y: x * y
    divisao = lambda x, y: x / y

    resultado = None

    while True:
        try:
            if resultado is not None:
                n_1 = resultado
                print(f'O número {n_1} foi utilizado novamente para essa conta.')
            else:
                n_1 = float(input('Digite o primeiro número: '))
            operacao = input('Digite a operação (+, -, *, /): ').strip()
            n_2 = float(input('Digite o segundo número: '))

            if operacao == '+':
                resultado = somar(n_1, n_2)
                print(f'O resultado foi: {resultado}')
            elif operacao == '-':
                resultado = subtracao(n_1, n_2)
                print(f'O resultado foi: {resultado}')
            elif operacao == '*':
                resultado = multiplicacao(n_1, n_2)
                print(f'O resultado foi: {resultado}')
            elif operacao == '/':
                resultado = divisao(n_1, n_2)
                print(f'O resultado foi: {resultado}')
            else:
                print('A operação escolhida não é válida')
                break

            escolha = input('Agora escolha (v) para voltar, (c) para continuar com o mesmo número e (r) para resetar: ').strip().lower()

            if escolha == 'v':
                voltar_ao_menu_principal()
                break
            elif escolha == 'c':
                continue
            elif escolha == 'r':
                resultado = None
            else:
                print('Escolha inválida')
                resultado = None

        except ZeroDivisionError:
            print('Erro: Não é possível fazer divisão por zero')
            resultado = None

        except ValueError:
            print('Erro: por favor digite apenas números')

def main():
    os.system('cls')
    menu_principal()
    opcoes()


if __name__ == "__main__":
    main()
