import random
# 2) MENU DE TEMAS E SORTEIO
def escolher_tema():
    print("1 - Animais")
    print("2 - frutas")
    print("3 - paises")
    op = int(input("Escolha o tema: "))

    if op == 1: arquivo = "animais.txt"
    elif op == 2: arquivo = "frutas.txt"
    elif op == 3: arquivo = "paises.txt"

    with open(arquivo) as f:
        palavras = f.read().split()
    return random.choice(palavras).lower()

# 3) JOGO DA FORCA SIMPLESa
def jogar():
    palavra = escolher_tema()
    escondida = ["_"] * len(palavra)
    erros = 0
    letras = ""

    while erros < 6 and "_" in escondida:
        print(" ".join(escondida))
        print("Erros:", erros)
        l = input("Letra: ").lower()

        if l in palavra and l not in letras:
            for i in range(len(palavra)):
                if palavra[i] == l:
                    escondida[i] = l
        elif l not in letras:
            erros += 1

        letras += l

    if "_" not in escondida:
        print("VOCE GANHOU!")
    else:
        print("PERDEU! Palavra:", palavra)

if(__name__ == "__main__"):
    jogar()