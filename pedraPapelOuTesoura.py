import random

listaDeOpcoes: list = ["pedra", "papel", "tesoura"]
listaDeEscolhas: list = []

print("--- JOKENPO ---")
print("--- O JOGO E UM MELHOR DE 3 O JOGADOR QUE PONTUAR 2 OU MAIS VEZES E O VENCEDOR ---")

player1 = str(input("Informe o seu Nickname: ")).upper()
pontospl1: int = 0

player2 = str(input("Informe o seu Nickname: ")).upper()
pontospl2: int = 0

contador: int = 3
    
while contador > 0:

    escolha1 = str(input("Escolha pedra, papel ou tesoura: "))
    escolha2 = str(input("EScolha pedra, papel, ou tesoura: "))
                

    if escolha1 in listaDeOpcoes and escolha2 in listaDeOpcoes:

        listaDeEscolhas.append(escolha1)
        listaDeEscolhas.append(escolha2)

        vencedor = random.choice(listaDeEscolhas)

        if vencedor == escolha1:

            print(f"O VENCEDOR DESTE ROUND E {player1}\n")
            pontospl1 = pontospl1 + 1           
                
        else:

            print(f"O VENCEDOR DESTE ROUND E {player2}\n")
            pontospl2 = pontospl2 + 1
            
        contador = contador - 1

    else:

        print("Escolha Inválida\n")
        print("Escolha novamente...\n")
            

if pontospl1 > pontospl2:
     
     print(f"O VENCEDOR DO JOGO E {player1}")

else:
     
     print(f"O VENCEDOR DO JOGO E {player2}")





