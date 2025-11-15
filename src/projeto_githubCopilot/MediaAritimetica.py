#OTIMIZADO O CODIGO COM O COPILOT

print("-" * 20)
print("CÁLCULO DA MÉDIA ARITMÉTICA")

def ler_nota(numero):
    """
    Solicita ao usuário uma nota e valida se é um número float.

    Args:
        numero (int): O número da nota a ser solicitada.

    Returns:
        float: Nota informada pelo usuário.
    """
    while True:
        try:
            return float(input(f"Digite a {numero}ª nota: "))
        except ValueError:
            print("Valor inválido! Por favor, digite um número válido para a nota.")

def calcular_media(*notas):
    """
    Calcula a média aritmética de uma lista de notas.

    Args:
        *notas (float): Notas para calcular a média.

    Returns:
        float: Média aritmética das notas.
    """
    return sum(notas) / len(notas)

def main():
    """
    Função principal que executa o cálculo da média aritmética.
    """
    notas = [ler_nota(i) for i in range(1, 4)]
    media = calcular_media(*notas)
    print(f"A média aritmética das notas é: {media:.2f}")

if __name__ == "__main__":
    main()


print("-" * 20)