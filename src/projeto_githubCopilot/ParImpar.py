#OTIMIZADO CODIGO COM GITHUB COPILOT 

"""

Este script solicita ao usuário um número inteiro e informa se ele é par ou ímpar.
Inclui tratamento de exceções para garantir que o valor digitado seja válido.

"""

def verificar_paridade(numero: int) -> str:
    """
    Verifica se o número é par ou ímpar.

    Args:
        numero (int): Número inteiro a ser verificado.

    Returns:
        str: Mensagem indicando se o número é par ou ímpar.
    """
    if numero % 2 == 0:
        return f"O número {numero} é PAR."
    else:
        return f"O número {numero} é ÍMPAR."

def main():
    print("-" * 20)
    try:
        numero = int(input("Digite um número inteiro: "))
    except ValueError:
        print("Valor inválido! Por favor, digite um número inteiro.")
        return
    print(verificar_paridade(numero))
    print("-" * 20)

if __name__ == "__main__":
    main()