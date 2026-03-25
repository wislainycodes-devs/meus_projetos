import random
print("Hello, World!")
nome = input("digite seu nome: ")
print("olá ,{}".format(nome))
print("agora iremos realizar um jogo, na qual voce deve adivinhar numeros aleatorios")
numero = random.randint(1,100)
while True:
    resposta = int(input("digite um numero entre 1 e 100: "))
    if resposta == numero:
        print("parabens voce acertou o numero")
        break
    elif resposta < numero:
        print("o numero é maior")
    else:
        print("o numero é menor")
    
