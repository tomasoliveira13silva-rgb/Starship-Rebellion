import pygame
import random
import os

# Inicializando o Pygame
pygame.init()

# Configurações da tela
largura_tela = 800
altura_tela = 600
tela = pygame.display.set_mode((largura_tela, altura_tela))
pygame.display.set_caption('Starship Rebellion')

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
NEON_AZUL = (0, 255, 255)
NEON_ROXO = (255, 0, 255)
NEON_VERDE = (0, 255, 0)

# FPS
clock = pygame.time.Clock()
FPS = 60

# Função para carregar imagem com fallback e redimensionamento
def carregar_imagem(caminho, cor_fallback, tamanho=(50, 40)):
    if os.path.exists(caminho):
        try:
            imagem = pygame.image.load(caminho)
            imagem = pygame.transform.scale(imagem, tamanho)
            return imagem
        except pygame.error:
            print(f"Erro ao carregar imagem: {caminho}. Usando fallback.")
            imagem = pygame.Surface(tamanho)
            imagem.fill(cor_fallback)
            return imagem
    else:
        print(f"Imagem não encontrada: {caminho}. Usando fallback.")
        imagem = pygame.Surface(tamanho)
        imagem.fill(cor_fallback)
        return imagem

# Carregando imagens com fallback e redimensionamento
fundo = carregar_imagem('imagens/fundo.png', PRETO, tamanho=(largura_tela, altura_tela))
nave_imagem = carregar_imagem('/home/programhacker/Área de trabalho/IDE/Starship_Rebellion/imagens/nave.png', NEON_AZUL, tamanho=(80, 40))
inimigo_imagem = carregar_imagem('/home/programhacker/Área de trabalho/IDE/Starship_Rebellion/imagens/inimigo.png', NEON_ROXO, tamanho=(80, 40))
tiro_imagem = carregar_imagem('/home/programhacker/Área de trabalho/IDE/Starship_Rebellion/imagens/tiro.png', NEON_VERDE, tamanho=(10, 5))

# Imagens para a animação de explosão
explosao_imagens = [carregar_imagem(f'/home/programhacker/Área de trabalho/IDE/Starship_Rebellion/imagens/explosão_{i}.png', NEON_ROXO, tamanho=(50, 40)) for i in range(1, 6)]

# Classe da Nave do Jogador
class Nave:
    def __init__(self):
        self.imagem = nave_imagem
        self.rect = self.imagem.get_rect()
        self.rect.left = 10
        self.rect.centery = altura_tela // 2
        self.velocidade = 5
        self.vidas = 3

    def mover(self, tecla):
        if tecla[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.velocidade
        if tecla[pygame.K_DOWN] and self.rect.bottom < altura_tela:
            self.rect.y += self.velocidade

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)

# Classe do Inimigo
class Inimigo:
    def __init__(self):
        self.imagem = inimigo_imagem
        self.rect = self.imagem.get_rect()
        self.rect.x = largura_tela
        self.rect.y = random.randint(0, altura_tela - 40)
        self.velocidade = 2

    def mover(self):
        self.rect.x -= self.velocidade
        if self.rect.right < 0:
            self.rect.x = largura_tela
            self.rect.y = random.randint(0, altura_tela - 40)

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)

# Classe do Tiro
class Tiro:
    def __init__(self, x, y):
        self.imagem = tiro_imagem
        self.rect = self.imagem.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        self.velocidade = 7

    def mover(self):
        self.rect.x += self.velocidade

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)

# Classe da Explosão (agora independente, gerenciada numa lista própria)
class Explosao:
    def __init__(self, x, y):
        self.frames = explosao_imagens
        self.frame_atual = 0
        self.rect = self.frames[self.frame_atual].get_rect()
        self.rect.center = (x, y)
        self.timer = 0
        self.finalizada = False

    def atualizar(self):
        self.timer += 1
        if self.timer >= 5:
            self.timer = 0
            self.frame_atual += 1
            if self.frame_atual >= len(self.frames):
                self.finalizada = True

    def desenhar(self, tela):
        if not self.finalizada:
            tela.blit(self.frames[self.frame_atual], self.rect)

# Tela de Game Over
def tela_game_over(pontuacao):
    fonte_grande = pygame.font.SysFont('Arial', 60)
    fonte_pequena = pygame.font.SysFont('Arial', 30)
    tela.blit(fundo, (0, 0))
    texto = fonte_grande.render('GAME OVER', True, NEON_ROXO)
    tela.blit(texto, (largura_tela // 2 - texto.get_width() // 2, altura_tela // 2 - 80))
    texto_pont = fonte_pequena.render(f'Pontuação final: {pontuacao}', True, BRANCO)
    tela.blit(texto_pont, (largura_tela // 2 - texto_pont.get_width() // 2, altura_tela // 2))
    texto_sair = fonte_pequena.render('Pressione qualquer tecla para sair', True, NEON_AZUL)
    tela.blit(texto_sair, (largura_tela // 2 - texto_sair.get_width() // 2, altura_tela // 2 + 60))
    pygame.display.update()
    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                esperando = False
            if evento.type == pygame.KEYDOWN:
                esperando = False

# Função para desenhar a tela
def desenhar_tela(nave, tiros, inimigos, explosoes, pontuacao):
    tela.blit(fundo, (0, 0))
    nave.desenhar(tela)
    for tiro in tiros:
        tiro.desenhar(tela)
    for inimigo in inimigos:
        inimigo.desenhar(tela)
    for explosao in explosoes:
        explosao.desenhar(tela)

    fonte = pygame.font.SysFont('Arial', 30)
    texto = fonte.render(f'Pontuação: {pontuacao}', True, BRANCO)
    tela.blit(texto, (10, 10))

    texto_vidas = fonte.render(f'Vidas: {nave.vidas}', True, BRANCO)
    tela.blit(texto_vidas, (largura_tela - 120, 10))

    pygame.display.update()

# Função principal
def jogo():
    global largura_tela, altura_tela, tela
    nave = Nave()
    inimigos = [Inimigo() for _ in range(5)]
    tiros = []
    explosoes = []  # Lista separada para explosões
    pontuacao = 0
    rodando = True
    fullscreen = False

    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    tiro = Tiro(nave.rect.right, nave.rect.centery)
                    tiros.append(tiro)
                if evento.key == pygame.K_F11:
                    fullscreen = not fullscreen
                    if fullscreen:
                        tela = pygame.display.set_mode((largura_tela, altura_tela), pygame.FULLSCREEN)
                    else:
                        tela = pygame.display.set_mode((largura_tela, altura_tela))

        teclas = pygame.key.get_pressed()
        nave.mover(teclas)

        for inimigo in inimigos:
            inimigo.mover()

        # Movimenta tiros e verifica colisões
        tiros_para_remover = set()
        inimigos_para_remover = set()

        for i, tiro in enumerate(tiros):
            tiro.mover()
            if tiro.rect.left > largura_tela:
                tiros_para_remover.add(i)
                continue
            for j, inimigo in enumerate(inimigos):
                if j not in inimigos_para_remover and tiro.rect.colliderect(inimigo.rect):
                    explosoes.append(Explosao(inimigo.rect.centerx, inimigo.rect.centery))
                    tiros_para_remover.add(i)
                    inimigos_para_remover.add(j)
                    pontuacao += 10
                    break

        # Remove tiros e inimigos atingidos (de trás pra frente para não bagunçar índices)
        for i in sorted(tiros_para_remover, reverse=True):
            tiros.pop(i)
        for j in sorted(inimigos_para_remover, reverse=True):
            inimigos.pop(j)
            inimigos.append(Inimigo())

        # Verifica colisão da nave com inimigos
        inimigos_colididos = set()
        for j, inimigo in enumerate(inimigos):
            if nave.rect.colliderect(inimigo.rect):
                nave.vidas -= 1
                explosoes.append(Explosao(inimigo.rect.centerx, inimigo.rect.centery))
                inimigos_colididos.add(j)
                if nave.vidas <= 0:
                    rodando = False
                break

        for j in sorted(inimigos_colididos, reverse=True):
            inimigos.pop(j)
            inimigos.append(Inimigo())

        # Atualiza e limpa explosões finalizadas
        for explosao in explosoes:
            explosao.atualizar()
        explosoes = [e for e in explosoes if not e.finalizada]

        desenhar_tela(nave, tiros, inimigos, explosoes, pontuacao)
        clock.tick(FPS)

    tela_game_over(pontuacao)
    pygame.quit()

# Iniciar o jogo
jogo()