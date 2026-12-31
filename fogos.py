import math
import random

import pygame

pygame.init()

L, A = 540, 960   # tamanho em que desenhamos (9:16), ampliado para a tela
CORES = [(255, 80, 80), (255, 200, 60), (80, 200, 255),
         (140, 255, 120), (220, 120, 255), (255, 255, 255)]
GRAVIDADE = 90
HORA_DO_2027 = 7.0
HORA_DA_FRASE = 10.0

# Abre em tela cheia no monitor em retrato (se houver)
MONITORES = pygame.display.get_desktop_sizes()
MONITOR = next((i for i, (l, a) in enumerate(MONITORES) if a > l), 0)
janela = pygame.display.set_mode(MONITORES[MONITOR], pygame.FULLSCREEN, display=MONITOR)
LARGURA, ALTURA = janela.get_size()
pygame.mouse.set_visible(False)
relogio = pygame.time.Clock()

tela = pygame.Surface((L, A))
fonte_ano = pygame.font.Font(None, 260)
fonte_frase = pygame.font.Font(None, 72)


def pontos_do_texto(texto, centro_y, passo=6):
    """Posições dos pixels acesos do texto, de 'passo' em 'passo'."""
    imagem = fonte_ano.render(texto, False, (255, 255, 255), (0, 0, 0))
    esquerda = (L - imagem.get_width()) // 2
    topo = centro_y - imagem.get_height() // 2
    return [(esquerda + x, topo + y)
            for x in range(0, imagem.get_width(), passo)
            for y in range(0, imagem.get_height(), passo)
            if imagem.get_at((x, y))[0] > 128]


class Faisca:
    def __init__(self, x, y, cor, forca):
        angulo = random.uniform(0, math.tau)
        v = random.uniform(0.2, 1.0) * forca
        self.x, self.y = x, y
        self.vx, self.vy = math.cos(angulo) * v, math.sin(angulo) * v
        self.cor = cor
        self.vida = self.vida_total = random.uniform(1.0, 1.8)

    def atualizar(self, dt):
        self.vx *= 1 - 1.2 * dt   # resistência do ar
        self.vy = self.vy * (1 - 1.2 * dt) + GRAVIDADE * dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vida -= dt

    def desenhar(self):
        forca = max(0.0, self.vida / self.vida_total)
        cor = [int(c * forca) for c in self.cor]
        pygame.draw.circle(tela, cor, (int(self.x), int(self.y)), 2)


def reiniciar():
    """Zera tudo. A semente fixa faz o show sair igual em toda gravação."""
    random.seed(2027)
    foguetes = []
    for i in range(14):
        foguetes.append({"hora": 0.2 + i * 0.45,
                         "x": random.uniform(80, L - 80),
                         "alvo": random.uniform(130, 500),
                         "y": A, "cor": random.choice(CORES)})
    return 0.0, foguetes, [], []


alvos = pontos_do_texto("2027", A // 2 - 40)
tempo, foguetes, faiscas, letras = reiniciar()
rastro = pygame.Surface((L, A))
rastro.fill((38, 38, 38))   # quanto apaga por quadro: menor = rastro maior
executando = True

while executando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False
        elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
            executando = False
        elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            tempo, foguetes, faiscas, letras = reiniciar()
            tela.fill((0, 0, 0))

    dt = relogio.tick(60) / 1000
    tempo += dt
    tela.blit(rastro, (0, 0), special_flags=pygame.BLEND_RGB_SUB)

    for f in foguetes[:]:
        if tempo < f["hora"]:
            continue
        f["y"] -= 650 * dt
        pygame.draw.circle(tela, (255, 220, 160), (int(f["x"]), int(f["y"])), 3)
        if f["y"] <= f["alvo"]:
            faiscas += [Faisca(f["x"], f["y"], f["cor"], 260) for _ in range(110)]
            foguetes.remove(f)

    # explosão que vira o número
    if tempo >= HORA_DO_2027 and not letras:
        for alvo in alvos:
            a = random.uniform(0, math.tau)
            r = random.uniform(60, 330)
            letras.append(((L / 2 + math.cos(a) * r, A / 2 - 40 + math.sin(a) * r), alvo))

    for faisca in faiscas:
        faisca.atualizar(dt)
        faisca.desenhar()
    faiscas = [f for f in faiscas if f.vida > 0]

    if letras:
        t = tempo - HORA_DO_2027
        abrir = min(1.0, t / 0.6)                      # explode do centro
        juntar = min(1.0, max(0.0, (t - 0.8) / 1.8))   # forma o número
        juntar = juntar * juntar * (3 - 2 * juntar)
        for (ex, ey), (ax, ay) in letras:
            x = L / 2 + (ex - L / 2) * abrir
            y = A / 2 - 40 + (ey - (A / 2 - 40)) * abrir
            x += (ax - x) * juntar
            y += (ay - y) * juntar
            cor = random.choice(((255, 200, 60), (255, 220, 100), (255, 255, 210)))
            pygame.draw.circle(tela, cor, (int(x), int(y)), 3)

    # brilho: cópia pequena e borrada somada por cima
    quadro = tela.copy()
    brilho = pygame.transform.smoothscale(tela, (L // 6, A // 6))
    quadro.blit(pygame.transform.smoothscale(brilho, (L, A)), (0, 0),
                special_flags=pygame.BLEND_RGB_ADD)

    if tempo >= HORA_DA_FRASE:
        frase = fonte_frase.render("Feliz Ano Novo!", True, (255, 255, 255))
        frase.set_alpha(min(255, int((tempo - HORA_DA_FRASE) * 255)))
        quadro.blit(frase, frase.get_rect(center=(L // 2, A // 2 + 110)))

    escala = min(LARGURA / L, ALTURA / A)
    ampliado = pygame.transform.smoothscale(quadro, (int(L * escala), int(A * escala)))
    janela.fill((0, 0, 0))
    janela.blit(ampliado, ampliado.get_rect(center=(LARGURA // 2, ALTURA // 2)))
    pygame.display.flip()

pygame.quit()
