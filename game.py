import pygame
import time
import random
import sys

#===============================================
# Inicializa o pygame
pygame.init()

#===============================================
# Define largura e altura da janela
largura = 800
altura = 600

#===============================================
# Cria a janela
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Os_xt")

#===============================================
# carregar imagems
bala_img = pygame.image.load("bala.jpeg")
player = pygame.image.load("player.jpeg")
Fundo = pygame.image.load("grama.jpeg")
inimigo = pygame.image.load("inimigo.jpeg")
GameOver = pygame.image.load("gameover.jpg")
GameOver = pygame.transform.scale(GameOver, (largura, altura))

#==============================================
#Define o inimigo (coordenadas no mundo)
inimigo_x = random.randint(0, 800)
inimigo_y = random.randint(0, 600)
velocidade_inimigo = 0.8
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
velocidade = 1
balas = []
velocidade_bala = 2

#===============================================
# Define altura e largura do fundo
largura_fundo = Fundo.get_width()
altura_fundo = Fundo.get_height()

#===============================================
# Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN:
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
# Atualizar câmera para deixar player sempre no centro
    camera_x = player_x_world - largura // 2
    camera_y = player_y_world - altura // 2

#===============================================
#Faz a grama se repetir pela tela
    for x in range(-largura_fundo, largura + largura_fundo, largura_fundo):
        for y in range(-altura_fundo, altura + altura_fundo, altura_fundo):
            tela.blit(Fundo, (x - camera_x % largura_fundo, y - camera_y % altura_fundo))

#================================================
#inimigo segue player (usando coordenadas do mundo)
    if abs(inimigo_x - player_x_world) > 2:
        if inimigo_x < player_x_world:
            inimigo_x += velocidade_inimigo
        else:
            inimigo_x -= velocidade_inimigo

    if abs(inimigo_y - player_y_world) > 2:
        if inimigo_y < player_y_world:
            inimigo_y += velocidade_inimigo
        else:
            inimigo_y -= velocidade_inimigo

#================================================
#Mover balas e detectar colisão com inimigo
    for bala in balas[:]:
        bala[1] -= velocidade_bala
        tela.blit(bala_img, (bala[0] - camera_x, bala[1] - camera_y))
        if abs(bala[0] - inimigo_x) < 40 and abs(bala[1] - inimigo_y) < 40:
            balas.remove(bala)
            while True:
                inimigo_x = random.randint(0, 800)
                inimigo_y = random.randint(0, 600)
                if abs(inimigo_x - player_x_world) > 200 and abs(inimigo_y - player_y_world) > 200:
                    break
        elif bala[1] < 0:
            balas.remove(bala)

#================================================
#Desenha inimigo
    tela.blit(inimigo, (inimigo_x - camera_x, inimigo_y - camera_y))

#================================================
#Desenha player (sempre no centro da tela)
    tela.blit(player, (largura//2 - player.get_width()//2, altura//2 - player.get_height()//2))

#================================================
#Colisão
    if abs(inimigo_x - player_x_world) < 50 and abs(inimigo_y - player_y_world) < 50:
        vida_player -= 1
        while True:
            inimigo_x = random.randint(0, 800)
            inimigo_y = random.randint(0, 600)
            if abs(inimigo_x - player_x_world) > 200 and abs(inimigo_y - player_y_world) > 200:
                break
        time.sleep(0.5)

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
