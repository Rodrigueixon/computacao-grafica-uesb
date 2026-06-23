# ==============================================================================
#                      UNIVERSIDADE ESTADUAL DO SUDOESTE DA BAHIA - UESB
#                         DEPARTAMENTO DE CIÊNCIAS COMPUTAÇÃO
#                      DISCIPLINA: COMPUTAÇÃO GRÁFICA (2026.1)
# ==============================================================================
# TRABALHO: Animação Autônoma com Efeito Parallax (Flappy Bird)
# AUTORES: 
#   - Rodrigo Aguiar
#   - Rafael Pinto
#
# ------------------------------------------------------------------------------
# INSTRUÇÕES DE EXECUÇÃO:
# 
# 1. Como instalar o Pygame (via Terminal/Prompt de Comando):
#    pip install pygame
#
# 2. Como executar o código:
#    Abra o terminal na pasta onde este arquivo está salvo e digite:
#    python animacao.py
# ------------------------------------------------------------------------------
# DESCRIÇÃO: Este programa renderiza uma animação contínua utilizando técnicas 
#            de rolagem lateral e Parallax (múltiplas camadas de profundidade 
#            com velocidades distintas), simulando o voo suave e autônomo 
#            de um pássaro em um cenário em movimento.
# ==============================================================================

import pygame
import math
import random
import sys

# Inicializa o Pygame
pygame.init()

# Configurações da tela
LARGURA = 800
ALTURA = 500
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Computação Gráfica - Flappy Bird Autônomo")

# Cores (RGB)
CEU_AZUL = (115, 197, 207)
NUVEM_COR = (240, 240, 240)
MONTANHA_COR = (100, 155, 100)
VERDE_GRAMA = (110, 190, 80)
TERRA = (210, 180, 140)
TRONCO = (139, 69, 19)
COPA_ARVORE = (34, 139, 34)
CASA_COR = (220, 100, 100)
TELHADO_COR = (165, 42, 42)

relogio = pygame.time.Clock()
FPS = 60

# --- CLASSES DO CENÁRIO ---

class Nuvem:
    def __init__(self):
        self.x = random.randint(0, LARGURA)
        self.y = random.randint(20, 120)
        self.velocidade = random.uniform(0.2, 0.5)
        self.tamanho = random.randint(30, 50)

    def atualizar(self):
        self.x -= self.velocidade
        if self.x < -100:
            self.x = LARGURA + 50
            self.y = random.randint(20, 120)

    def desenhar(self):
        pygame.draw.circle(tela, NUVEM_COR, (int(self.x), int(self.y)), self.tamanho)
        pygame.draw.circle(tela, NUVEM_COR, (int(self.x + self.tamanho*0.6), int(self.y - 10)), int(self.tamanho*0.8))
        pygame.draw.circle(tela, NUVEM_COR, (int(self.x - self.tamanho*0.6), int(self.y + 5)), int(self.tamanho*0.7))

class PassaroFundo:
    def __init__(self):
        self.x = random.randint(LARGURA, LARGURA + 400)
        self.y = random.randint(50, 200)
        self.velocidade = random.uniform(1.5, 2.5)
        self.tamanho = random.randint(5, 8)
        self.tempo_asa = random.uniform(0, 10)

    def atualizar(self):
        self.x -= self.velocidade
        self.tempo_asa += 0.3
        if self.x < -50:
            self.x = LARGURA + random.randint(50, 300)
            self.y = random.randint(50, 200)

    def desenhar(self):
        asa_y = math.sin(self.tempo_asa) * (self.tamanho / 2)
        ponto_central = (int(self.x), int(self.y))
        ponto_esq = (int(self.x - self.tamanho), int(self.y - asa_y))
        ponto_dir = (int(self.x + self.tamanho), int(self.y - asa_y))
        pygame.draw.line(tela, (80, 130, 140), ponto_central, ponto_esq, 2)
        pygame.draw.line(tela, (80, 130, 140), ponto_central, ponto_dir, 2)

class ElementoCenario:
    def __init__(self, tipo, x):
        self.tipo = tipo
        self.x = x
        self.y = 380
        self.velocidade = 1.2

    def atualizar(self):
        self.x -= self.velocidade
        if self.x < -100:
            self.x = LARGURA + random.randint(50, 200)
            self.tipo = random.choice(["arvore", "casa"])

    def desenhar(self):
        if self.tipo == "arvore":
            pygame.draw.rect(tela, TRONCO, (int(self.x), self.y - 40, 15, 40))
            pygame.draw.circle(tela, COPA_ARVORE, (int(self.x + 7), self.y - 45), 25)
        elif self.tipo == "casa":
            pygame.draw.rect(tela, CASA_COR, (int(self.x), self.y - 35, 40, 35))
            pontos = [(self.x - 5, self.y - 35), (self.x + 20, self.y - 55), (self.x + 45, self.y - 35)]
            pygame.draw.polygon(tela, TELHADO_COR, pontos)
            pygame.draw.rect(tela, (30, 30, 30), rect=(int(self.x + 15), self.y - 18, 10, 18))

class FlappyBirdAutonomo:
    def __init__(self):
        self.x = 150
        self.y_central = 200
        self.y = 200
        self.tempo_voo = 0
        self.tempo_asa = 0

    def atualizar(self):
        self.tempo_voo += 0.04
        self.tempo_asa += 0.4
        self.y = self.y_central + (math.sin(self.tempo_voo) * 40)

    def desenhar(self):
        pygame.draw.circle(tela, (247, 202, 24), (int(self.x), int(self.y)), 18)
        pygame.draw.circle(tela, (255, 255, 255), (int(self.x + 8), int(self.y - 5)), 5)
        pygame.draw.circle(tela, (0, 0, 0), (int(self.x + 9), int(self.y - 5)), 2)
        pontos_bico = [(self.x + 15, self.y - 3), (self.x + 27, self.y + 2), (self.x + 15, self.y + 7)]
        pygame.draw.polygon(tela, (244, 128, 36), pontos_bico)
        
        altura_asa = math.sin(self.tempo_asa) * 12
        pygame.draw.ellipse(tela, (250, 230, 90), (int(self.x - 12), int(self.y - 4), 16, int(max(2, abs(altura_asa)))))

# --- INICIALIZAÇÃO DOS OBJETOS ---

passaro_principal = FlappyBirdAutonomo()
nuvens = [Nuvem() for _ in range(5)]
passaros_fundo = [PassaroFundo() for _ in range(4)]
elementos_frente = [ElementoCenario("arvore", 300), ElementoCenario("casa", 600), ElementoCenario("arvore", 900)]
montanhas_x = 0

# --- LOOP PRINCIPAL ---
executando = True
while executando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # --- ATUALIZAÇÕES ---
    passaro_principal.atualizar()
    for n in nuvens: n.atualizar()
    for p in passaros_fundo: p.atualizar()
    for e in elementos_frente: e.atualizar()
    
    montanhas_x -= 0.3
    if montanhas_x <= -800:
        montanhas_x = 0

    # --- DESENHOS ---
    tela.fill(CEU_AZUL)

    for n in nuvens: n.desenhar()
    for p in passaros_fundo: p.desenhar()

    for i in range(3):
        mx = montanhas_x + (i * 400)
        pygame.draw.polygon(tela, MONTANHA_COR, [(mx, 380), (mx + 200, 230), (mx + 400, 380)])

    for e in elementos_frente: e.desenhar()

    pygame.draw.rect(tela, VERDE_GRAMA, (0, 380, LARGURA, 25))
    pygame.draw.rect(tela, TERRA, (0, 405, LARGURA, 100))
    pygame.draw.line(tela, (80, 150, 60), (0, 380), (LARGURA, 380), 3)

    passaro_principal.desenhar()

    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
sys.exit()