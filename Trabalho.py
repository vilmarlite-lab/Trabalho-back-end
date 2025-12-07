# coding utf-8
def Notas_aluno():
    print("--- Vamos calcular a média das suas notas! ---")

    Notas = {}
    while True:
        nome = input("Antes de tudo, me diga o seu nome: ").strip()

        if nome.replace(' ', '').isalpha():
            if nome:
                break

        print(" Nome inválido. Digite um nome que contenha apenas letras e espaços.")
    while True:
        entrada_notas = input(
            f"Digite suas notas separadas por espaço (0-10): ").strip()

        if not entrada_notas:
            print("Nenhuma nota digitada. Por favor, digite suas notas.")
            continue

        try:
            notas_candidatas = [float(nota) for nota in entrada_notas.split()]

            if any(nota < 0 or nota > 10 for nota in notas_candidatas):
                print(
                    "Alguma nota que você colocou é inválida! As notas devem estar entre 0 e 100. Por favor, tente novamente.")
                continue
            lista_notas = notas_candidatas
            break

        except ValueError:
            print("Erro na digitação. Digite apenas números separados por espaço.")

    Notas[nome] = lista_notas

    print("\n" + "="*40)
    print("RESULTADO FINAL")
    print("="*40)

    for nome, notas in Notas.items():

        if len(notas) > 0:
            media = sum(notas) / len(notas)
        else:
            media = 0.0

        if media >= 6:
            situacao = "Aprovado"
        elif media < 3:
            situacao = "Reprovado"
        else:
            situacao = "Recuperação"

        print(f"Aluno:   {nome}")
        print(f"Notas:   {notas}")
        print(f"Média:   {media:.1f}")
        print(f"Situação: {situacao}")
        print("-" * 20)


Notas_aluno()
