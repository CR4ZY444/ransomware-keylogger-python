# Simulação simples de registro de texto

while True:
    texto = input("Digite algo (ou sair): ")

    if texto.lower() == "sair":
        break

    with open("registro.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")

print("Fim da simulação!")
