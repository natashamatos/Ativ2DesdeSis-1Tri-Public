import adivinhacao
import forca

while (True):
    print("1 - Adivinhação")
    print("2 - Forca")
    print("0 - Sair")


    opcao = int(input("Digite a opção desejada:"))

    if opcao == 1:
        adivinhacao.jogar()
    elif opcao == 2:
        forca.jogar()
    elif opcao == 0:
        break
    else:
        print("Opção inválida")