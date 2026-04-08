import random


def calcular_digito(cpf_parcial):
    # Define o peso inicial com base no tamanho do CPF parcial
    peso = len(cpf_parcial) + 1
    total = 0

    # Multiplica cada dígito pelo peso regressivo
    for digito in cpf_parcial:
        total += int(digito) * peso
        peso -= 1

    # Aplica a regra oficial do CPF
    digito = (total * 10) % 11

    # Se passar de 9, o dígito vira 0
    return digito if digito <= 9 else 0


def gerar_cpf():
    # Gera os 9 primeiros dígitos aleatórios
    nove_digitos = ""

    for _ in range(9):
        nove_digitos += str(random.randint(0, 9))

    # Calcula o primeiro dígito verificador
    digito_1 = calcular_digito(nove_digitos)

    # Junta os 9 dígitos com o primeiro verificador
    dez_digitos = nove_digitos + str(digito_1)

    # Calcula o segundo dígito verificador
    digito_2 = calcular_digito(dez_digitos)

    # Retorna o CPF completo
    return f"{nove_digitos}{digito_1}{digito_2}"


def formatar_cpf(cpf):
    # Deixa o CPF no formato 000.000.000-00
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"


def exibir_menu():
    print("\n" + "=" * 40)
    print("      GERADOR DE CPF EM PYTHON")
    print("=" * 40)
    print("1 - Gerar 1 CPF")
    print("2 - Gerar vários CPFs")
    print("3 - Sair")
    print("=" * 40)


def main():
    while True:
        
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            
            cpf = gerar_cpf()
            print(f"\nCPF gerado: {formatar_cpf(cpf)}")

        elif opcao == "2":
            
            quantidade = input("Quantos CPFs deseja gerar? ").strip()

            if not quantidade.isdigit():
                print("\n Digite apenas números inteiros.")
                continue

            quantidade = int(quantidade)

            if quantidade <= 0:
                print("\nDigite um número maior que zero.")
                continue
             
            print("\nCPFs gerados:")
            for _ in range(quantidade):
                cpf = gerar_cpf()
                print(formatar_cpf(cpf))

        elif opcao == "3":
            print("\nPrograma encerrado.")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    main()