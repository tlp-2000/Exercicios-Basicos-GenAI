#OTIMIZADO O CODIGO JA EXISTENTE COM USO DO COPILOT

"""
Este módulo verifica se uma frase digitada pelo usuário é um palíndromo.
Um palíndromo é uma palavra ou frase que pode ser lida da mesma forma de trás para frente,
desconsiderando espaços e diferenças entre maiúsculas e minúsculas.
"""

def main():
    """
    Solicita ao usuário uma frase, remove espaços e verifica se é um palíndromo.
    """
    frase = input('Digite uma frase: ').strip().upper()
    # Remove todos os espaços da frase
    junto_palavra = ''.join(frase.split())
    # Verifica se a frase sem espaços é igual à sua inversa
    if junto_palavra == junto_palavra[::-1]:
        print("Temos um palíndromo")
    else:
        print("Não temos um palíndromo")


if __name__ == "__main__":
    main()
