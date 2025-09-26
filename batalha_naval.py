import random

# Tabuleiro vazio 5x5
def criar_tabuleiro():
    return [['~'] * 5 for _ in range(5)]

# Imprime o tabuleiro
def mostrar_tabuleiro(tab):
    for linha in tab:
        print(' '.join(linha))

# Posiciona navios no tabuleiro (simples: 3 navios de tamanho 1)
def posicionar_navios(tab):
    navios = 0
    while navios < 3:
        x = random.randint(0, 4)
        y = random.randint(0, 4)
        if tab[x][y] == '~':
            tab[x][y] = 'N'  # N de Navio
            navios += 1

# Verifica se ganhou (não tem navios no tabuleiro)
def venceu(tab):
    for linha in tab:
        if 'N' in linha:
            return False
    return True

# Jogo principal
def jogo():
    tab_jogador = criar_tabuleiro()
    tab_pc = criar_tabuleiro()

    posicionar_navios(tab_jogador)
    posicionar_navios(tab_pc)

    print("Bem-vindo ao Batalha Naval!")
    while True:
        print("\nSeu tabuleiro:")
        mostrar_tabuleiro(tab_jogador)
        print("\n
