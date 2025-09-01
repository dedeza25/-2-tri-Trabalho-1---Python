import random

def obter_numero_usuario():
    while True:
        entrada = input("Digite um número entre 1 e 100: ").strip()
        if not entrada:
            print("❌ Entrada vazia. Tente novamente.")
            continue
        if not entrada.isdigit():
            print("❌ Por favor, digite apenas números.")
            continue

        numero = int(entrada)
        if 1 <= numero <= 100:
            return numero
        else:
            print("❌ Número fora do intervalo permitido (1 a 100).")

def jogar_adivinhacao():
    print("🎯 Bem-vindo ao Jogo de Adivinhação!")
    print("Tente adivinhar o número que estou pensando entre 1 e 100.")
    print("Você tem 7 tentativas.\n")

    numero_secreto = random.randint(1, 100)
    tentativas = 7

    for tentativa in range(1, tentativas + 1):
        print(f"🔁 Tentativa {tentativa} de {tentativas}")
        palpite = obter_numero_usuario()

        if palpite == numero_secreto:
            print(f"🎉 Parabéns! Você acertou o número {numero_secreto} em {tentativa} tentativa(s)!")
            break
        elif palpite < numero_secreto:
            print("🔼 Muito baixo!")
        else:
            print("🔽 Muito alto!")

        if tentativa == tentativas:
            print(f"💥 Fim de jogo! O número era {numero_secreto}.")
            break

    while True:
        jogar_novamente = input("\nDeseja jogar novamente? (s/n): ").strip().lower()
        if jogar_novamente == 's':
            print("\n🔁 Reiniciando o jogo...\n")
            jogar_adivinhacao()  # chamada recursiva para reiniciar
            break
        elif jogar_novamente == 'n':
            print("👋 Obrigado por jogar! Até a próxima.")
            break
        else:
            print("❗ Digite apenas 's' ou 'n'.")

# Início do programa
if __name__ == "__main__":
    jogar_adivinhacao()
