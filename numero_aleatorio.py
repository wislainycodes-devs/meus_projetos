import random

print("Hello, World!")

nome = input("Digite seu nome: ")
print(f"Olá, {nome}!")
print("Agora iremos realizar um jogo, no qual você deve adivinhar um número aleatório de 1 a 100.")

numero = random.randint(1, 100)
chutes = []  # array para guardar todas as tentativas

while True:
    entrada = input("Digite um número entre 1 e 100 (ou 'sair' para encerrar): ")
    if entrada.lower() == 'sair':
        print("Jogo encerrado. Até a próxima!")
        break

    if not entrada.isdigit():
        print("Por favor, digite um número válido.")
        continue

    resposta = int(entrada)
    if resposta < 1 or resposta > 100:
        print("Número fora do intervalo, tente novamente.")
        continue

    chutes.append(resposta)

    if resposta == numero:
        print("Parabéns, você acertou o número!")
        print(f"Total de tentativas: {len(chutes)}")
        print(f"Chutes: {chutes}")
        break
    elif resposta < numero:
        print("O número é maior.")
    else:
        print("O número é menor.")
    
