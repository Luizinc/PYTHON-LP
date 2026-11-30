from dataclasses import dataclass
import os

os.system('cls')

ARQUIVO = 'gestao_clientes.csv'

@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str

def salvar_cliente():
    print('\n== CADASTRAR CLIENTE ==')
    try:
        cadastrar = Cliente(
            nome=input('digite seu nome: '),
            email=input('digite seu email: '),
            telefone=input('digite seu telefone: ')
        )
        with open(ARQUIVO, 'a') as arquivo_clientes:
            arquivo_clientes.write(f'{cadastrar.nome},{cadastrar.email},{cadastrar.telefone}\n')
        print('Cliente cadastrado com sucesso!')
    except ValueError:
        print('Algum dado informado não está correto, tente novamente')

def mostrar_todos_cliente():
    print('\n== TODOS CLIENTES ==')
    lista_clientes = []
    try:
        with open(ARQUIVO, 'r') as arquivo_cliente:
            for linha in arquivo_cliente:
                nome, email, telefone = linha.strip().split(',')
                lista_clientes.append(Cliente(nome, email, telefone))

        for cliente in lista_clientes:
            print(f'Nome: {cliente.nome}')
            print(f'E-mail: {cliente.email}')
            print(f'Telefone: {cliente.telefone}')
            print('===============================')
    except FileNotFoundError:
        print('Nenhum cliente cadastrado ainda.')
    except ValueError:
        print('Erro ao ler os dados do arquivo.')

while True:
    print('''
=== GESTÃO DE CLIENTES ===
1 - CADASTRAR CLIENTES
2 - EXIBIR TODOS OS CLIENTE
3 - SAIR
''')
    try:
        opcao = int(input('digite a opção desejada: '))
        print()
        match opcao:
            case 1:
                salvar_cliente()
            case 2:
                mostrar_todos_cliente()
            case 3:
                exit()
            case _:
                print('opção invalida tente novamente!')
    except ValueError:
        print('digite apenas um numero, tente novamente...')

    input('Pressione uma tecla para continuar...')
    os.system('cls')
