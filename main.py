print("Sistema de verificação de idade")

nome = input("Digite seu nome: ")
n = nome.replace(" ", "")
if n.isalpha() == True:
    print('Nome inválido.')

idade = int(input("Digite sua idade: "))

if idade < 0 or idade > 120:
    print("Idade inválida.")
else:
    if idade > 18:
        print(nome, "é maior de idade.")
    else:
        print(nome, "é menor de idade.")
    