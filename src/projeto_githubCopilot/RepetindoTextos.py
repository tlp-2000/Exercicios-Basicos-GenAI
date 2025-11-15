print("-" * 20)

print("BEM VINDO........ ")

while True:
    try:
        numero = int(input("Digite um número inteiro: "))
        break
    except ValueError:
        print("Valor inválido! Por favor, digite um número inteiro.")

try:
    texto = str(input("Digite um texto: "))
except ValueError:
    print("Valor inválido! Por favor, digite um texto.")
    exit()

for i in range(numero):
    print(f"{i + 1 } VEZES - {texto.capitalize().center(10)}")

print("-" * 20)

