# Pesquisa de opnião

quantidade_excelente = 0
quantidade_ruim = 0

# Estrutura de repetição
for i in range(0,50):
 print(f'\n Quantidade de entrevistado {i + 0} \n')

 # Entrada
 nome = input('Digite se nome''\n')
 idade = input('Digite sua idade''\n')
 print('Qual é sua opinião')
 print('1- Excelente \n' '2- Bom \n' '3- Ruim \n')
 opiniao = int(input('Digite o numero da opção desejada' '\n'))

 # Processamento
 if opiniao == 1:
   quantidade_excelente += 1
 elif opiniao == 3:
   quantidade_ruim += 1

# Saída
print('\n Aguarde o Resultado ......................\n')
print(quantidade_excelente, 'Opinião Excelente \n')
print(quantidade_ruim, 'Opinião Ruim \n')


