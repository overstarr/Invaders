import pygame
from PPlay.window import *
from PPlay.sprite import *
import random





def menu(janela, em_jogo, em_menu, em_dificuldades,em_ranking):

    janela.set_title("menu")

    play = Sprite("play.png")
    botao_dificuldades = Sprite("dificuldades.png")
    ranking = Sprite("ranking.png")
    sair= Sprite("sair.png")
    
    sair.y=600
    sair.x=600

    play.y = 100
    play.x = 250

    botao_dificuldades.y = 300
    botao_dificuldades.x = 250

    ranking.y = 500
    ranking.x = 250

    janela.set_background_color((0, 140, 200))

    play.draw()
    botao_dificuldades.draw()
    ranking.draw()
    sair.draw()

    mouse = janela.get_mouse()

    if mouse.is_over_object(play) and mouse.is_button_pressed(1):
        em_menu = False
        em_jogo = True
        em_dificuldades= False
    if mouse.is_over_object(botao_dificuldades) and mouse.is_button_pressed(1):
        em_menu = False
        em_jogo = False
        em_dificuldades= True
    if mouse.is_over_object(sair) and mouse.is_button_pressed(1):
        janela.close()
    if mouse.is_over_object(ranking) and mouse.is_button_pressed(1):
        em_menu = False
        em_ranking = True

    janela.update()

    return em_menu, em_jogo, em_dificuldades,em_ranking




def criar_monstros(linha,coluna):
    matriz=[None]*linha
    for i in range(linha):
        matriz[i]=[None]*coluna
    for a in range(linha):
        for b in range(coluna):
            matriz[a][b]=Sprite("monstro.png")
    return matriz
def posicionar_monstros(inimigos):
    for i in range(len(inimigos)):
        for j in range(len(inimigos[i])):
            ESPACO_X= (inimigos[i][j].width)/2
            ESPACO_Y=(inimigos[i][j].height)/2
            if i == 0 and j == 0:
                inimigos[i][j].x = 100
                inimigos[i][j].y = 30
            

            elif j == 0:
                inimigos[i][j].x = inimigos[i-1][j].x
                inimigos[i][j].y = ( inimigos[i-1][j].y + inimigos[i-1][j].height + ESPACO_Y)
            

            else:
                inimigos[i][j].x = (inimigos[i][j-1].x + inimigos[i][j-1].width + ESPACO_X)
                inimigos[i][j].y = inimigos[i][j-1].y
            

def nave(janela):
    nave=Sprite("nave.png")
    nave.x=(janela.width/2)
    nave.y=600
    return nave



def resetar_jogo(linha,coluna,janela,jogador, inimigos):

    inimigos = criar_monstros(linha,coluna)
    posicionar_monstros(inimigos)
    jogador.x = janela.width/2
    return jogador, inimigos


def monstro_atirar(inimigos,tiros_inimigos):
    vivos = []
    for i in range(len(inimigos)):
        for j in range(len(inimigos[i])):
            if inimigos[i][j] != None:
                vivos.append(inimigos[i][j])

    if len(vivos) == 0:
        return
    powpow = random.choice(vivos)

    tiro = Sprite("tiro_inimigo.png")
    tiro.x = powpow.x + powpow.width / 2
    tiro.y = powpow.y + powpow.height
    tiros_inimigos.append(tiro)

def pontuacao(nome,pontos):
    from datetime import datetime
    agora= datetime.now()
    data= agora.strftime("%d/%m/%Y")
    with open("ranking.txt","a",encoding="utf-8") as arquivo:
        arquivo.write(f"{nome};{pontos};{data}\n")

def carregar_ranking():
    try:
        with open("ranking.txt", "r") as arquivo:
            linhas = arquivo.readlines()
        jogadores = []
        for linha in linhas:
            partes = linha.strip().split(";")
            if len(partes) == 3:
                nome, pontos, data = partes
                jogadores.append((nome, int(pontos), data))
        jogadores.sort(key=lambda x: x[1], reverse=True)
        return jogadores[:5]
    except FileNotFoundError:
        return []


    

def jogo(pontos,fase,cooldown, cooldown_inimigos, recarga_inimigos, tiros, tiros_inimigos, vidas, invencivel, tempo_invencivel, piscar_timer, jogador, facil, medio, dificil, fps, janela, inimigos, direcao, em_jogo, em_menu, em_dificuldades,proxima_fase):
    janela.set_background_color((7, 11, 52))
    janela.set_title("jogo")
    keyboard = janela.get_keyboard()
    vel=200
    dificuldade=0.5
    if facil:
        linha_base = 4
        coluna_base = 4
        velx= 200
        dificuldade=0.5
        base_recarga= 2.0
    elif medio:
        linha_base = 5
        coluna_base = 5
        velx=400
        dificuldade= 0.4
        base_recarga= 1.0
    elif dificil:
        linha_base = 6
        coluna_base = 6
        velx=600
        dificuldade= 0.3
        base_recarga=0.5
    else:
        linha_base = 4
        coluna_base = 4
        velx=200
        base_recarga= 2.0
    bateu= False

    #PROGRAMAÇAO DA NAVE

    if janela.keyboard.key_pressed("a"):
        jogador.x-=vel*janela.delta_time()
    if janela.keyboard.key_pressed("d"):
        jogador.x+=vel*janela.delta_time()

    
    if keyboard.key_pressed("SPACE") and cooldown >= dificuldade:

        tiro = Sprite("tiro.png")

        tiro.x = jogador.x + jogador.width/2
        tiro.y = jogador.y

        tiros.append(tiro)

        cooldown = 0

    for tiro in tiros[:]:
        tiro.y -= 500 * janela.delta_time()
        tiro.draw()

        if tiro.y < 0:
            tiros.remove(tiro)
            continue

        acertou = False 

        for i in range(len(inimigos)):
            if acertou:
                break
            for j in range(len(inimigos[i])):
                if inimigos[i][j]== None:
                    continue
                if tiro.collided(inimigos[i][j]):
                    tiros.remove(tiro)
                    inimigos[i][j] = None
                    pontos += 100 * fase
                    janela.draw_text(f"Pontos: {pontos}", 10, 130, size=30, color=(0, 255, 0))  
                    acertou = True
                    break

    cooldown_inimigos += janela.delta_time()
    if cooldown_inimigos >= recarga_inimigos:
        monstro_atirar(inimigos, tiros_inimigos)
        cooldown_inimigos = 0
        recarga_inimigos = base_recarga + random.uniform(-0.5, 0.5)
    
    for tiroin in tiros_inimigos[:]:
        tiroin.y += 300 * janela.delta_time()
        tiroin.draw()
        if tiroin.y > janela.height:
            tiros_inimigos.remove(tiroin)
            continue
    
        if tiroin.collided(jogador) and invencivel==False:
            tiros_inimigos.remove(tiroin)
            vidas -= 1
            jogador.x = janela.width / 2
            jogador.y = 600

            if vidas <= 0:
                inimigos = criar_monstros(linha_base, coluna_base)
                posicionar_monstros(inimigos)
                tiros.clear()
                tiros_inimigos.clear()
                vidas = 3
                em_jogo = False
                em_menu = True
                nome = input(f"Game Over! Sua pontuação foi {pontos}. Digite seu nome: ")
                pontuacao(nome,pontos)
                pontos = 0
                fase = 1
            else:
                invencivel = True
                tempo_invencivel = 0
                piscar_timer = 0
            

    if invencivel:
        tempo_invencivel += janela.delta_time()
        piscar_timer += janela.delta_time()

        if piscar_timer < 0.2:
            jogador.draw()
        elif piscar_timer >= 0.4:
            piscar_timer = 0 

        if tempo_invencivel >= 2.0:
            invencivel = False
    else:
        jogador.draw() 


    for i in range(len(inimigos)):
        for j in range(len(inimigos[i])):
            if inimigos[i][j] == None:
                continue
            inimigos[i][j].x += velx * direcao * janela.delta_time()
            inimigos[i][j].draw()
            if inimigos[i][j].x >= 650:
                bateu = True

            if inimigos[i][j].x <= 0:
                bateu = True

    if bateu:

        direcao *= -1

        for i in range(len(inimigos)):
            for j in range(len(inimigos[i])):
                if inimigos[i][j] == None:
                    continue
                inimigos[i][j].y += 20
                inimigos[i][j].x += 10 * direcao
    for i in range(len(inimigos)):
            for j in range(len(inimigos[i])):      
                if inimigos[i][j] is None:
                    continue     
                if inimigos[i][j].collided(jogador):
                    nome = input(f"Game Over! Sua pontuação foi {pontos}. Digite seu nome: ")
                    pontuacao(nome, pontos)
                    pontos = 0
                    fase = 1
                    jogador, inimigos = resetar_jogo(linha_base, coluna_base, janela, jogador, inimigos)
                    em_jogo = False
                    em_menu = True
                    em_dificuldades = False


    todos_mortos = True
    for i in range(len(inimigos)):
        for j in range(len(inimigos[i])):
            if inimigos[i][j]!= None:
                todos_mortos = False
    if todos_mortos and not proxima_fase:
        proxima_fase = True
        fase += 1
        nova_linha = min(linha_base + fase - 1, 8)
        nova_coluna = min(coluna_base + fase - 1, 8)
        inimigos = criar_monstros(nova_linha, nova_coluna)
        posicionar_monstros(inimigos)
        tiros.clear()
        tiros_inimigos.clear()
        recarga_inimigos = max(0.3, recarga_inimigos - 0.2)


    if proxima_fase and not todos_mortos:
        proxima_fase = False

    janela.draw_text(f"Fase: {fase}", 10, 90, size=30, color=(255, 255, 0))
    if keyboard.key_pressed("ESC"):
        jogador, inimigos = resetar_jogo(linha_base,coluna_base,janela, jogador, inimigos) 
        tiros.clear()
        pontos=0
        fase=1
        em_jogo = False
        em_menu = True
        em_dificuldades = False
    
    janela.draw_text( f"FPS: {fps}",10, 10, size=30,color=(255,255,255))
    janela.draw_text(f"Vidas: {vidas}", 10, 50, size=30, color=(255, 0, 0))
    janela.draw_text(f"Pontos: {pontos}", 10, 130, size=30, color=(0, 255, 0))
    
    janela.update()

    return pontos,fase,cooldown, cooldown_inimigos, recarga_inimigos, tiros, tiros_inimigos, vidas, invencivel, tempo_invencivel, piscar_timer, jogador, facil, medio, dificil, fps, janela, inimigos, direcao, em_jogo, em_menu, em_dificuldades,proxima_fase



def dificuldades(modo_facil,modo_medio,modo_dificil,janela, em_jogo, em_menu, em_dificuldades):
    janela.set_background_color((0, 255, 0))
    janela.set_title("dificuldades")
    mouse = janela.get_mouse()
    keyboard = janela.get_keyboard()


    facil= Sprite("fácil.png")
    medio=Sprite("médio.png")
    dificil=Sprite("dificil.png")

    facil.y = 100
    facil.x = 500

    medio.y = 300
    medio.x = 500

    dificil.y = 500
    dificil.x = 500
    facil.draw()
    medio.draw()
    dificil.draw()
    if mouse.is_over_object(facil) and mouse.is_button_pressed(1):
        em_menu = False
        em_jogo = True
        em_dificuldades= False
        modo_facil=True
    if mouse.is_over_object(medio) and mouse.is_button_pressed(1):
        em_menu = False
        em_jogo = True
        em_dificuldades= False
        modo_medio=True
    if mouse.is_over_object(dificil) and mouse.is_button_pressed(1):
        em_menu = False
        em_jogo = True
        em_dificuldades= False
        modo_dificil=True
    
    if keyboard.key_pressed("ESC"):
        em_jogo = False
        em_menu = True
        em_dificuldades= False
    
    janela.update()
    return modo_facil,modo_medio,modo_dificil,em_menu, em_jogo, em_dificuldades

def ranking(janela, em_menu, em_dificuldades, em_ranking):
    janela.set_background_color((0, 0, 50))
    janela.set_title("Ranking")
    keyboard = janela.get_keyboard()

    jogadores = carregar_ranking()

    janela.draw_text("TOP 5 DO RANKING", 180, 30, size=40, color=(255, 215, 0))

    if len(jogadores) == 0:
        janela.draw_text("Ninguém ainda :( )", 180, 200, size=30, color=(255,255,255))
    else:
        for i, (nome, pontos, data) in enumerate(jogadores):
            y = 120 + i * 80
            janela.draw_text(f"{i+1}. {nome}", 80, y, size=28, color=(255, 255, 255))
            janela.draw_text(f"{pontos} pts", 350, y, size=28, color=(0, 255, 0))
            janela.draw_text(f"{data}", 500, y, size=22, color=(180, 180, 180))

    janela.draw_text("ESC para voltar", 230, 630, size=25, color=(150, 150, 150))

    if keyboard.key_pressed("ESC"):
        em_ranking = False
        em_menu = True

    janela.update()
    return em_menu, em_dificuldades, em_ranking

def main():

    janela = Window(700, 700)


    em_menu = True
    em_jogo = False
    em_dificuldades = False
    em_ranking= False
    facil=False
    medio=False
    dificil=False
    linha=4
    coluna=4
    inimigos= criar_monstros(linha,coluna)
    posicionar_monstros(inimigos)
    direcao = 1
    delta=0
    contador=0
    fps=0
    jogador = nave(janela)
    tiros=[]
    fase = 1
    cooldown=0
    vidas=3
    tiros_inimigos= []
    cooldown_inimigos = 0
    recarga_inimigos = 2.0 
    invencivel = False
    tempo_invencivel = 0
    piscar_timer=0
    pontos=0
    proxima_fase = False
    
    while True:
        delta += janela.delta_time()
        cooldown+=janela.delta_time()
        contador += 1
        if delta >= 1:
            fps=contador
            contador=0
            delta=0
        if em_menu == True:
            em_menu, em_jogo, em_dificuldades,em_ranking = menu(janela, em_jogo, em_menu, em_dificuldades,em_ranking)

        elif em_jogo == True:
            pontos,fase,cooldown, cooldown_inimigos, recarga_inimigos, tiros, tiros_inimigos, vidas, invencivel, tempo_invencivel, piscar_timer, jogador, facil, medio, dificil, fps, janela, inimigos, direcao, em_jogo, em_menu, em_dificuldades,proxima_fase= jogo(pontos,fase,cooldown, cooldown_inimigos, recarga_inimigos,tiros, tiros_inimigos, vidas, invencivel,tempo_invencivel, piscar_timer,jogador, facil, medio, dificil, fps,janela, inimigos, direcao, em_jogo, em_menu, em_dificuldades,proxima_fase)
        elif em_dificuldades == True:
           facil,medio,dificil,em_menu, em_jogo, em_dificuldades = dificuldades(facil,medio,dificil,janela, em_jogo, em_menu, em_dificuldades)
        elif em_ranking == True:
            em_menu, em_dificuldades, em_ranking = ranking(janela, em_menu, em_dificuldades, em_ranking)

 
main()