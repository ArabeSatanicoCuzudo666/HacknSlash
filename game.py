import pygame
import time
import random
import sys
import math

#===============================================
#Inicializa o pygame
pygame.init()
clock = pygame.time.Clock()

#===============================================
#Define largura e altura da janela
largura = 800
altura = 600

#===============================================
#Cria a janela
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Os_xt")

#===============================================
#carregar imagems
bala_img = pygame.image.load("bala.jpeg").convert_alpha()
player = pygame.image.load("player.jpeg").convert_alpha()
caixaTxT = pygame.image.load("caixatxt.jpeg").convert_alpha()
Fundo = pygame.image.load("grama.jpeg").convert()
inimigo = pygame.image.load("inimigo.jpeg").convert_alpha()
GameOver = pygame.image.load("gameover.jpg").convert()
GameOver = pygame.transform.scale(GameOver, (largura, altura))

#==============================================
#cache tamanhos
player_w = player.get_width()
player_h = player.get_height()
inimigo_w = inimigo.get_width()
inimigo_h = inimigo.get_height()
bala_w = bala_img.get_width()
bala_h = bala_img.get_height()

#==============================================
#Define o inimigo (coordenadas no mundo)
inimigo_x = random.randint(0, 800)
inimigo_y = random.randint(0, 600)
velocidade_inimigo = 7
vida_inimigo = 1

#===============================================
#Define a movimentacao do fundo
camera_x = 0
camera_y = 0

#===============================================
#Define o player
player_x_world = 400 #Coordenada X
player_y_world = 300 #Coordenada Y
vida_player = 5
velocidade = 10
balas = []
velocidade_bala = 11

#===============================================
# Define altura e largura do fundo
largura_fundo = Fundo.get_width()
altura_fundo = Fundo.get_height()

inimigo_rect = pygame.Rect(inimigo_x, inimigo_y, inimigo_w, inimigo_h)
bala_rect = pygame.Rect(0,0,bala_w,bala_h)

#===============================================
#Define a caixa de texto

caixaTxT_x_world = 500 #Coordenada X
caixaTxT_y_world = 300 #Coordenada Y
player_perto_caixa = False

#Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN and len(balas) < 20:
                balas.append([player_x_world, player_y_world])

#===============================================
#Detectar teclas
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_w]:
        player_y_world -= velocidade
    if teclas[pygame.K_s]:
        player_y_world += velocidade
    if teclas[pygame.K_a]:
        player_x_world -= velocidade
    if teclas[pygame.K_d]:
        player_x_world += velocidade

#===============================================
#Atualizar câmera para deixar o player sempre no centro
    camera_x = player_x_world - largura // 2
    camera_y = player_y_world - altura // 2

#===============================================
#Faz a grama se repetir pela tela
    for x in range(-largura_fundo, largura + largura_fundo, largura_fundo):
        for y in range(-altura_fundo, altura + altura_fundo, altura_fundo):
            tela.blit(Fundo, (x - camera_x % largura_fundo, y - camera_y % altura_fundo))

#================================================
#inimigo segue player (usando coordenadas do mundo)

    distancia_x = player_x_world - inimigo_x
    distancia_y = player_y_world - inimigo_y
    distancia = math.hypot(distancia_x, distancia_y)

    if distancia != 0:
        inimigo_x += velocidade_inimigo * distancia_x / distancia
        inimigo_y += velocidade_inimigo * distancia_y / distancia

#================================================
#Mover balas e detectar colisão com inimigo
    inimigo_rect.topleft = (inimigo_x, inimigo_y)

    for bala in balas[:]:
        bala[1] -= velocidade_bala
        tela.blit(bala_img, (bala[0] - camera_x, bala[1] - camera_y))

        bala_rect.topleft = (bala[0], bala[1])

        if bala_rect.colliderect(inimigo_rect):
            balas.remove(bala)
            while True:
                inimigo_x = random.randint(0, 500)
                inimigo_y = random.randint(0, 500)
                if abs(inimigo_x - player_x_world) > 200 and abs(inimigo_y - player_y_world) > 200:
                    break
        elif bala[1] < 0:
            balas.remove(bala)

#===============================================
#Colisao com caixa de texto

    perto = abs(caixaTxT_x_world - player_x_world) < 200 and abs(caixaTxT_y_world - player_y_world) < 200

    if perto and not player_perto_caixa:
        print("foi")
    player_perto_caixa = perto

#================================================
#Desenhar inimigo:
#Converter posição no mundo para tela
    inimigo_tela_x = inimigo_x - camera_x
    inimigo_tela_y = inimigo_y - camera_y

#Desenha o inimigo somente se estiver visível na tela
    if (-inimigo_w < inimigo_tela_x < largura and
     -inimigo_h < inimigo_tela_y < altura):
    
     tela.blit(inimigo, (inimigo_tela_x, inimigo_tela_y))

#=================================================
#Desenha caixa de texto

     tela.blit(caixaTxT, (caixaTxT_x_world - camera_x, caixaTxT_y_world - camera_y))

#================================================
#Desenha player (sempre no centro da tela)
    tela.blit(player, (largura//2 - player_w//2, altura//2 - player_h//2))

#================================================
#Colisão
    player_rect = pygame.Rect(player_x_world, player_y_world, player_w, player_h)
    inimigo_rect.topleft = (inimigo_x, inimigo_y)

    if player_rect.colliderect(inimigo_rect):
        vida_player -= 1
        print(vida_player)
        while True:
            inimigo_x = random.randint(0, 800)
            inimigo_y = random.randint(0, 600)
            if abs(inimigo_x - player_x_world) > 200 and abs(inimigo_y - player_y_world) > 200:
                break

#===============================================
#Game over
    if vida_player <= 0:
        tela.blit(GameOver, (0, 0))
        pygame.display.flip()
        time.sleep(2)  # Mostra Game Over por 2 segundos

        # Reset do jogo
        balas.clear()
        vida_player = 5
        player_x_world = 400
        player_y_world = 300
        while True:
            inimigo_x = random.randint(0, 800) #Spawn em posicao aleatoria
            inimigo_y = random.randint(0, 600)
            if abs(inimigo_x - player_x_world) > 200 and abs(inimigo_y - player_y_world) > 200:
                break

#==============================================
# Atualiza a tela
    pygame.display.flip()
    clock.tick(60)