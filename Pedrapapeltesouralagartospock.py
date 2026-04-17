import random

# Opções do jogo
opcoes = ["pedra", "papel", "tesoura", "lagarto", "spock"]

# Regras (quem ganha de quem + mensagem)
regras = {
    ("pedra", "tesoura"): "Pedra esmaga Tesoura",
    ("tesoura", "papel"): "Tesoura corta Papel",
    ("papel", "pedra"): "Papel cobre Pedra",
    ("pedra", "lagarto"): "Pedra esmaga Lagarto",
    ("lagarto", "spock"): "Lagarto envenena Spock",
    ("spock", "tesoura"): "Spock quebra Tesoura",
    ("tesoura", "lagarto"): "Tesoura decapita Lagarto",
    ("lagarto", "papel"): "Lagarto come Papel",
    ("papel", "spock"): "Papel refuta Spock",
    ("spock", "pedra"): "Spock vaporiza Pedra"
}

# Entrada do usuário
usuario = input("Escolha (pedra, papel, tesoura, lagarto, spock): ").lower().strip()

# Validação simples
if usuario not in opcoes:
    print("Opção inválida!")
else:
    # Escolha do computador
    computador = random.choice(opcoes)

    print(f"\nVocê escolheu: {usuario}")
    print(f"Computador escolheu: {computador}")

    # Verificação de empate
    if usuario == computador:
        print("Empate!")
    elif (usuario, computador) in regras:
        print(regras[(usuario, computador)])
        print("Você venceu")
    else:
        print(regras[(computador, usuario)])
        print("Computador venceu")