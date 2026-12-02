import time
from jogo_logica import (
    limpar_tela,
    criar_tabuleiro,
    exibir_tabuleiro,
    jogada_valida,
    aplicar_jogada,
    verificar_vitoria,
    verificar_empate,
    ia_aleatoria,
    ia_foco_vitoria,
    ia_foco_empate,
    ia_vencer_ou_bloquear
)

def ler_inteiro(mensagem, opcoes_validas):
    """Lê um número inteiro do usuário com tratamento de erros (try-except)."""
    while True:
        try:
            valor = int(input(mensagem))
            if valor in opcoes_validas:
                return valor
            print(f"Opção inválida! Escolha entre: {opcoes_validas}")
        except ValueError:
            print("Entrada inválida! Por favor, digite apenas números inteiros.")

def escolher_modo_jogo():
    """Exibe o menu inicial e retorna o modo de jogo escolhido."""
    limpar_tela()
    print("=== JOGO DA VELHA ===")
    print("1 - Jogador vs Jogador (Humano)")
    print("2 - Jogador vs Computador (Aleatório)")
    print("3 - Jogador vs Computador (Foco na Vitória)")
    print("4 - Jogador vs Computador (Foco no Empate)")
    print("5 - Jogador vs Computador (Vencer ou Bloquear)")
    return ler_inteiro("\nEscolha o modo de jogo (1-5): ", [1, 2, 3, 4, 5])

def executar_partida():
    modo = escolher_modo_jogo()
    tabuleiro = criar_tabuleiro()
    jogador_atual = 'X'

    while True:
        limpar_tela()
        print(f"=== JOGO DA VELHA (Modo {modo}) ===")
        exibir_tabuleiro(tabuleiro)

        # Define se a vez é de um humano ou do computador
        eh_turno_ia = (modo != 1 and jogador_atual == 'O')

        if eh_turno_ia:
            print("Vez do Computador ('O') pensando...")
            time.sleep(0.8)  # Pequena pausa para visualizar a jogada
            if modo == 2:
                posicao = ia_aleatoria(tabuleiro)
            elif modo == 3:
                posicao = ia_foco_vitoria(tabuleiro, 'O')
            elif modo == 4:
                posicao = ia_foco_empate(tabuleiro, 'O', 'X')
            elif modo == 5:
                posicao = ia_vencer_ou_bloquear(tabuleiro, 'O', 'X')
        else:
            print(f"Vez do Jogador '{jogador_atual}'")
            while True:
                posicao = ler_inteiro("Escolha uma posição (1-9): ", list(range(1, 10)))
                if jogada_valida(tabuleiro, posicao):
                    break
                print("Essa casa já está ocupada! Escolha outra posição.")

        aplicar_jogada(tabuleiro, posicao, jogador_atual)

        # Verifica condição de vitória
        if verificar_vitoria(tabuleiro, jogador_atual):
            limpar_tela()
            exibir_tabuleiro(tabuleiro)
            if eh_turno_ia:
                print("Fim de jogo! O Computador ('O') venceu!")
            else:
                print(f"Parabéns! O Jogador '{jogador_atual}' venceu a partida!")
            break

        # Verifica condição de empate
        if verificar_empate(tabuleiro):
            limpar_tela()
            exibir_tabuleiro(tabuleiro)
            print("Empate! Todas as casas foram preenchidas sem vencedor.")
            break

        # Alterna o jogador
        jogador_atual = 'O' if jogador_atual == 'X' else 'X'

if __name__ == "__main__":
    executar_partida()