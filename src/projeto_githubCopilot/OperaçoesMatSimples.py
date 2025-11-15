#PROMPT EXECUTADO = DO GERAL PARA ESPECÍFICO COMO DOCUMENTAÇAO DO COPILOT PEDE

"""
OperaçoesMatSimples.py

Este programa solicita ao usuário dois números e realiza uma operação matemática simples entre eles.
Todo o código está documentado para facilitar o entendimento.
O programa faz tratamento de erro para garantir que o usuário só digite números válidos.
"""

def solicitar_numero(mensagem):
    """
    Solicita ao usuário que digite um número.
    Repete a solicitação até que um valor numérico válido seja informado.
    """
    while True:
        entrada = input(mensagem)
        try:
            numero = float(entrada)
            return numero
        except ValueError:
            print("Entrada inválida! Por favor, digite apenas números.")

def main():
    """
    Função principal do programa.
    Solicita dois números ao usuário e realiza uma operação matemática simples.
    """
    print("=== Operações Matemáticas Simples ===")
    # Solicita o primeiro número
    num1 = solicitar_numero("Digite o primeiro número: ")
    # Solicita o segundo número
    num2 = solicitar_numero("Digite o segundo número: ")

    # Realiza uma operação simples (adição)
    resultado = num1 + num2

    # Exibe o resultado
    print(f"O resultado da soma entre {num1} e {num2} é: {resultado}")

if __name__ == "__main__":
    main()