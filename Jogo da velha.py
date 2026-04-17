def interface ():           # [] {}
    print('   0   1   2')
    print ("0 [{}] [{}] [{}] ".format(tabuleiro[0][0],tabuleiro[0][1],tabuleiro[0][2]))
    print ("1 [{}] [{}] [{}] ".format(tabuleiro[1][0],tabuleiro[1][1],tabuleiro[1][2]))
    print ("2 [{}] [{}] [{}] ".format(tabuleiro[2][0],tabuleiro[2][1],tabuleiro[2][2]))


def validarvitoria(rodada):
    global para
    if(tabuleiro[0][0] == rodada and tabuleiro[0][1] ==  rodada and tabuleiro[0][2] ==  rodada):
        interface()
        print('O {} venceu!'.format(rodada))
        para = True

    if(tabuleiro[1][0] == rodada and tabuleiro[1][1] ==  rodada and tabuleiro[1][2] ==  rodada):
        interface()
        print('O {} venceu!'.format(rodada))
        para = True

    if(tabuleiro[2][0] == rodada and tabuleiro[2][1] ==  rodada and tabuleiro[2][2] ==  rodada):
        interface()
        print('O {} venceu!'.format(rodada))
        para = True

    if(tabuleiro[0][0] == rodada and tabuleiro[1][0] ==  rodada and tabuleiro[2][0] ==  rodada):
        interface()
        print('O {} venceu!'.format(rodada))
        para = True

    if(tabuleiro[0][1] == rodada and tabuleiro[1][1] ==  rodada and tabuleiro[2][1] ==  rodada):
        interface()
        print('O {} venceu!'.format(rodada))
        para = True

    if(tabuleiro[0][2] == rodada and tabuleiro[1][2] ==  rodada and tabuleiro[2][2] ==  rodada):
        interface()
        print('O {} venceu!'.format(rodada))
        para = True

    if(tabuleiro[0][0] == rodada and tabuleiro[1][1] ==  rodada and tabuleiro[2][2] ==  rodada):
        interface()
        print('O {} venceu!'.format(rodada))
        para = True

    if(tabuleiro[2][0] == rodada and tabuleiro[1][1] ==  rodada and tabuleiro[0][2] ==  rodada):
        interface()
        print('O {} venceu!'.format(rodada))
        para = True


tabuleiro = [[" "," "," "],[" "," "," "],[" "," "," "]] 


para = False
rodada = "X"
jogadas = 0
while para == False:

    if jogadas == 9:
        interface()
        print('Empate! ')
        para = True
    interface()

    linha = int(input('Digite a linha escolhida: '))
    coluna = int(input('Digite a coluna escolhida: '))
    if rodada == 'X':
        tabuleiro[linha][coluna] = 'X'
        validarvitoria(rodada)

        jogadas += 1
        rodada = "O"
    elif rodada == 'O':
        tabuleiro[linha][coluna] = 'O'
        validarvitoria(rodada)

        jogadas += 1
        rodada = 'X'
  
print('Programa encerrado: ')