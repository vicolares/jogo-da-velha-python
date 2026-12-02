import os
import random

def limpar_tela():
    """Limpa o terminal de acordo com o sistema operacional."""
    os.system('cls' if os.name == 'nt' else 'clear')

def criar_tabuleiro():
    """Cria e retorna uma matriz 3x3 preenchida com espaços vazios."""
    return [[' ' for _ in range(3)] for _ in range(3)]

def exibir_tabuleiro(tabuleiro):
    """Exibe o tabuleiro formatado com índices de referência (1 a 9)."""
    print("\n   Tabuleiro        Posições")
    print("  ---+---+---      ---+---+---")
    for i in range(3):
        linha_jogo = f"   {tabuleiro[i][0]} | {tabuleiro[i][1]} | {tabuleiro[i][2]} "
        pos_ini = i * 3 + 1
        linha_guia = f"     {pos_ini} | {pos_ini+1} | {pos_ini+2} "
        print(f"{linha_jogo}    {linha_guia}")
        if i < 2:
            print("  ---+---+---      ---+---+---")
    print("  ---+---+---      ---+---+---\n")

def jogada_valida(tabuleiro, posicao):
    """Verifica se a posição (1 a 9) está livre."""
    if posicao < 1 or posicao > 9:
        return False
    linha = (posicao - 1) // 3
    coluna = (posicao - 1) % 3
    return tabuleiro[linha][coluna] == ' '

def aplicar_jogada(tabuleiro, posicao, simbolo):
    """Insere o símbolo ('X' ou 'O') na posição escolhida."""
    linha = (posicao - 1) // 3
    coluna = (posicao - 1) % 3
    tabuleiro[linha][coluna] = simbolo

def verificar_vitoria(tabuleiro, simbolo):
    """Verifica linhas, colunas e diagonais para o símbolo informado."""
    # Linhas e colunas
    for i in range(3):
        if all(tabuleiro[i][j] == simbolo for j in range(3)):
            return True
        if all(tabuleiro[j][i] == simbolo for j in range(3)):
            return True
    # Diagonais
    if all(tabuleiro[i][i] == simbolo for i in range(3)):
        return True
    if all(tabuleiro[i][2 - i] == simbolo for i in range(3)):
        return True
    return False

def verificar_empate(tabuleiro):
    """Retorna True se todas as casas estiverem preenchidas."""
    for linha in tabuleiro:
        if ' ' in linha:
            return False
    return True

def obter_posicoes_livres(tabuleiro):
    """Retorna uma lista com os números (1 a 9) das casas vazias."""
    return [pos for pos in range(1, 10) if jogada_valida(tabuleiro, pos)]

# =====================================================================
# ESTRATÉGIAS DO JOGADOR COMPUTADOR (FASE 2)
# =====================================================================

def encontrar_jogada_decisiva(tabuleiro, simbolo):
    """
    Testa cada casa livre para verificar se 'simbolo' vence imediatamente
    ao jogar nela. Retorna a posição vencedora ou None.
    """
    for pos in obter_posicoes_livres(tabuleiro):
        linha = (pos - 1) // 3
        coluna = (pos - 1) % 3
        tabuleiro[linha][coluna] = simbolo
        venceu = verificar_vitoria(tabuleiro, simbolo)
        tabuleiro[linha][coluna] = ' '  # Desfaz a simulação
        if venceu:
            return pos
    return None

def ia_aleatoria(tabuleiro):
    """1. Joga exclusivamente de forma aleatória."""
    return random.choice(obter_posicoes_livres(tabuleiro))

def ia_foco_vitoria(tabuleiro, simbolo_ia):
    """
    2. Joga com foco exclusivamente na vitória:
    Procura vencer imediatamente; se não der, prioriza centro e cantos
    para construir linhas ofensivas, sem se preocupar em bloquear o humano.
    """
    # Tenta vencer agora
    vitoria = encontrar_jogada_decisiva(tabuleiro, simbolo_ia)
    if vitoria:
        return vitoria

    # Prioriza posições ofensivas (Centro -> Cantos -> Bordas)
    livres = obter_posicoes_livres(tabuleiro)
    for preferencial in [5, 1, 3, 7, 9, 2, 4, 6, 8]:
        if preferencial in livres:
            return preferencial

def ia_foco_empate(tabuleiro, simbolo_ia, simbolo_humano):
    """
    3. Joga com foco exclusivamente no empate (defensiva):
    Prioriza bloquear ameaças imediatas do adversário e ocupar o centro/bordas
    para travar as linhas de ataque, evitando buscar vitórias agressivas.
    """
    # Bloqueia vitória imediata do oponente
    bloqueio = encontrar_jogada_decisiva(tabuleiro, simbolo_humano)
    if bloqueio:
        return bloqueio

    # Ocupa centro e meios (bordas) para neutralizar cruzamentos do oponente
    livres = obter_posicoes_livres(tabuleiro)
    for defensiva in [5, 2, 4, 6, 8, 1, 3, 7, 9]:
        if defensiva in livres:
            return defensiva

def ia_vencer_ou_bloquear(tabuleiro, simbolo_ia, simbolo_humano):
    """
    4. Joga para vencer a cada turno e, caso não seja possível,
    bloqueia a jogada vencedora do adversário humano.
    """
    # 1º: Tenta vencer neste turno
    vitoria = encontrar_jogada_decisiva(tabuleiro, simbolo_ia)
    if vitoria:
        return vitoria

    # 2º: Bloqueia a vitória do humano no próximo turno
    bloqueio = encontrar_jogada_decisiva(tabuleiro, simbolo_humano)
    if bloqueio:
        return bloqueio

    # 3º: Estratégia posicional (Centro -> Cantos -> Aleatório entre livres)
    livres = obter_posicoes_livres(tabuleiro)
    if 5 in livres:
        return 5
    cantos_livres = [c for c in [1, 3, 7, 9] if c in livres]
    if cantos_livres:
        return random.choice(cantos_livres)
    return random.choice(livres)