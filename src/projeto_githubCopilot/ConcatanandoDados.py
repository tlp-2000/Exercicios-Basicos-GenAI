"""
Este script solicita ao usuário dois dados via entrada padrão,
verifica se ambos são strings ou números, e então concatena ou soma os dados conforme apropriado.
Se os dados não forem totalmente texto ou números, eles serão concatenados como strings.
"""

print("-----------------------------")
print("BEM VINDO.....")

# Solicita ao usuário dois dados
dado1 = input("DIGITE A ALGUM DADO: ")
dado2 = input("DIGITE OUTRO DADO: ")

# Verifica se ambos os dados são strings
if isinstance(dado1, str) and isinstance(dado2, str):
    resultado = dado1 + " " + dado2
    print("DADOS CONCATENADOS: ", resultado)

# Verifica se ambos os dados são numéricos
elif dado1.isnumeric() and dado2.isnumeric():
    resultado = str(dado1) + " " + str(dado2)
    print("DADOS SOMADOS: ", resultado)

# Caso os dados não sejam totalmente texto ou números
else:
    print("Os dados fornecidos não são totalmente texto ou números. Concatenando como strings.")
    resultado = str(dado1) + " " + str(dado2)
    print("DADOS CONCATENADOS: ", resultado)

print("-----------------------------")