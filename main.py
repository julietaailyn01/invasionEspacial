import pygame
import random
import math
from pygame import mixer

pygame.init()



pantalla = pygame.display.set_mode((800, 600))
se_ejecutar = True
fondo=pygame.image.load('fondo.png')
pygame.display.set_caption("Invación Espacial")
icono=pygame.image.load('ovni.png')
pygame.display.set_icon(icono)

#texto final
fuente_final=pygame.font.Font('Game-Font.ttf',50)

def texto_final():
    fuenteFinal=fuente_final.render('TERMINO EL JUEGO',True,(255,255,255))
    pantalla.blit(fuenteFinal, (60,200))

#Musica
mixer.music.load('musica.mp3')
mixer.music.set_volume(0.1)
mixer.music.play(-1)

#Puntaje
puntaje=0
fuente=pygame.font.Font('Game-Font.ttf',32)
texto_x=10
texto_y=10
def mostrar_puntaje(x,y):
    texto=fuente.render(f"Puntaje: {puntaje}",True,(255,255,255))
    pantalla.blit(texto,(x,y))

#Jugador
img_jugador = pygame.image.load('jugador.png')
jugadorX=368
jugadorY=536
jugadorXCambio=0
def jugador(x,y):
    pantalla.blit(img_jugador,(x,y))

#Enemigo

img_enemigos=[]
enemigoX=[]
enemigoY=[]
enemigoXCambio=[]
enemigoYCambio=[]
cantidadEnemigos=8

for e in range(cantidadEnemigos):
    img_enemigos.append(pygame.image.load('enemigo.png'))
    enemigoX.append(random.randint(0,736))
    enemigoY.append(random.randint(0,200))
    enemigoXCambio.append(1)
    enemigoYCambio.append(50)


def enemigos(x,y,enemigo):
    pantalla.blit(img_enemigos[enemigo],(x,y))

#Balas
img_balas = pygame.image.load('bala.png')
balaX=jugadorX+32
balaY=500
balaYCambio=3
bala_visible=False

def balas(x,y):
    global bala_visible
    bala_visible=True
    pantalla.blit(img_balas,(x ,y + 10))

#Detectar colisiones
def detectar_colision(x_1,x_2,y_1,y_2):
    distancia = math.sqrt(math.pow(x_2 - x_1,2) + math.pow(y_2 - y_1,2))
    if distancia<30:
        return True
    else:
        return False


while se_ejecutar:
    pantalla.blit(fondo,(0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            se_ejecutar = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                jugadorXCambio= -2
            elif event.key == pygame.K_RIGHT:
                jugadorXCambio = 2
            if event.key == pygame.K_SPACE:
                mixer.Sound('disparo.mp3').play()
                if bala_visible==False:
                    balaX=jugadorX
                    balas(balaX, balaY)

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                jugadorXCambio = 0

    if balaY<-64:
        balaY=500
        bala_visible=False

    if bala_visible:
        balas(balaX, balaY)
        balaY -= balaYCambio

    jugadorX += jugadorXCambio
    if jugadorX <= 0:
        jugadorX = 0
    elif jugadorX >= 736:
        jugadorX = 736
    jugador(jugadorX,jugadorY)

    for e in range(cantidadEnemigos):

        if enemigoY[e]>500:
            for k in range(cantidadEnemigos):
                enemigoY[k]=1000
            texto_final(
            )

        enemigoX[e] += enemigoXCambio[e]
        if enemigoX[e] <= 0:
            enemigoXCambio[e]= 1
            enemigoY[e]+=enemigoYCambio[e]
        elif enemigoX[e] >= 736:
            enemigoXCambio[e] = -1
            enemigoY[e]+=enemigoYCambio[e]
        enemigos(enemigoX[e],enemigoY[e],e)

        colicion=detectar_colision(enemigoX[e],balaX,enemigoY[e],balaY)

        if colicion:
            mixer.Sound('golpe.mp3').play()
            balaY=500
            bala_visible=False
            puntaje+=1
            enemigoX[e]=random.randint(0,736)
            enemigoY[e]=random.randint(0,200)

    mostrar_puntaje(texto_x,texto_y)

    pygame.display.update()

