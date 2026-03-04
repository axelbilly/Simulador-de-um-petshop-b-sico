# perguntas chave
print('Escolha o tamanho do pelo do seu cachorro:')
print('1 - Curta')
print('2 - Médio')
print('3 - Longa')
tamanho_pelo = int(input('Qual é a sua escolha? '))

peso = float(input('Qual é o peso do seu cachorro (em kg)? '))
if peso <= 0:
    print('Peso inválido. Insira um valor maior que zero.')
    exit()

nome_cachorro = input('Qual é o nome do seu cachorro? ')

# preços base
if tamanho_pelo == 1:
    preco_base = 20.00
elif tamanho_pelo == 2:
    preco_base = 27.50
elif tamanho_pelo == 3:
    preco_base = 35.00
else:
    print('Opção inválida. Insira 1, 2 ou 3.')
    exit()

# multiplicador por peso
if peso < 5:
    multiplicador_kg = 1.7
elif 5 <= peso < 12:
    multiplicador_kg = 2.0
elif 12 <= peso < 22:
    multiplicador_kg = 2.4
elif 22 <= peso < 35:
    multiplicador_kg = 2.9
elif 35 <= peso < 50:
    multiplicador_kg = 3.5
else:
    multiplicador_kg = 4.2

preco_final = preco_base * multiplicador_kg

print(f'O preço final do banho para {nome_cachorro} é R$ {preco_final:.2f}')

# extras
resposta = input('Deseja pedir mais alguma coisa? (s/n) ')

while resposta.lower() == 's':
    item = input('Digite o que deseja pedir: ')
    print(f'{item} adicionado ao pedido.')
    resposta = input('Deseja pedir mais alguma coisa? (s/n) ')

print('Obrigado pela sua compra, volte sempre!')