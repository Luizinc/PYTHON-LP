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
    cadastrar = Cliente(
    nome=input('digite seu nome: '),
    emai=input('digite seu email: '),
    telefone=input('digite seu email: ')
    
    )
    with open (ARQUIVO, 'a') as arquivo_clientes:
        arquivo_clientes.write(cadastrar.nome, cadastrar.email, cadastrar.telefone)
    print('Cliente cadastrado com sucesso!')
    
def mostrar_todos_cliente():
    print('\n== TODOS CLIENTES ==')
    lista_clientes = []
    with open(ARQUIVO, 'r') as arquivo_cliente:
        for linha in arquivo_cliente:
            nome, email, telefone = linha.strip().split(',')
            lista_clientes.append(Cliente(nome, email, telefone))
    for cliente in lista_clientes:
        print(f'Nome: {cliente.nome}')
        print(f'E-mail: {cliente.email}')
        print(f'Telefone: {cliente.telefone}')
        print('===============================')
    
    
while True:
    print('''
=== GESTÃO DE CLIENTES ===
1 - CADASTRAR CLIENTES
2 - EXIBIR TODOS OS CLIENTE
3 - SAIR
''')
    
    opcao = int(input(('digite a opção desejada: ')))
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_cliente()
        case 3:
            exit()
        case _:
            print('opção invalida tente novamente!')
    input('Pressione uma tecla para continuar...')
    os.system('cls')