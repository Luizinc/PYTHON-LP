from dataclasses import dataclass
import os

os.system('cls' if os.name == 'nt' else 'clear')

@dataclass
class Cliente:
    nome: str
    idade: int
    altura: float

QUANTIDADE_CLIENTES = 2
ARQUIVO = 'dados_clientes.csv'
lista_clientes = []

def salvar_clientes(clientes):
    with open(ARQUIVO, 'a', encoding='utf-8') as arquivo_clientes:
        for cliente in clientes:
            # Adicionado o \n no final para pular linha no CSV
            arquivo_clientes.write(f'{cliente.nome},{cliente.idade},{cliente.altura}\n')
    print('\nClientes salvos com sucesso!\n')

def ler_dados_cliente():
    lista_clientes.clear()
    with open(ARQUIVO, 'r', encoding='utf-8') as arquivo_clientes:
        for linha in arquivo_clientes:
            if linha.strip(): # Ignora linhas em branco
                nome, idade, altura = linha.strip().split(',')
                lista_clientes.append(Cliente(
                    nome=nome.strip(),
                    idade=int(idade),
                    altura=float(altura)
                ))
    
    print('Exibindo dados dos clientes:')
    for cliente in lista_clientes:
        print(f'Nome: {cliente.nome}')
        print(f'Idade: {cliente.idade}')
        print(f'Altura: {cliente.altura:.2f}')
        print('===========================')

for i in range(QUANTIDADE_CLIENTES):
    print(f'--- Cadastro {i + 1} de {QUANTIDADE_CLIENTES} ---')
    novo_cliente = Cliente(
        nome=input('Digite seu nome: '),
        idade=int(input('Digite sua idade: ')),
        altura=float(input('Digite sua altura (ex: 1.75): '))
    )
    lista_clientes.append(novo_cliente)

salvar_clientes(lista_clientes)
ler_dados_cliente()
