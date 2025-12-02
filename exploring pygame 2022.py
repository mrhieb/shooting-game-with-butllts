import pygame
import random
pygame.init()
Running = True
surface = pygame.display.set_mode((1000, 500))
pygame.display.set_caption('Newest game')
body = pygame.image.load('Body.png')
pin = pygame.image.load("pin.png")
bull = pygame.image.load("Bullet.png")
body_x = 200
body_y = 200
body_xvel = 0
body_yvel = 0
pin_y = 200
pin_vel = 1
loaded = True
bullet_out= False
kill = False
bull_x = 600
clock = pygame.time.Clock()
bullets = []
body_dead = False
bullet_blits = []
while Running:
    clock.tick(120)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                pygame.quit()
            if event.key == pygame.K_w:
                body_yvel = -1
            if event.key == pygame.K_s:
                body_yvel = 1
            if event.key == pygame.K_a:
                body_xvel = -1
            if event.key == pygame.K_d:
                body_xvel = 1
            if event.key == pygame.K_SPACE and loaded == True:
                bullet_out = True
                loaded = False
                bullets.append([600, pin_y])
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_q:
                pygame.quit()
            if event.key == pygame.K_w:
                body_yvel = 0
            if event.key == pygame.K_s:
                body_yvel = 0
            if event.key == pygame.K_a:
                body_xvel = 0
            if event.key == pygame.K_d:
                body_xvel = 0
            if event.key == pygame.K_SPACE:
                loaded = True
                
                
    
    body_x += body_xvel
    body_y += body_yvel
    print(body_y)
    surface.fill((255,255,200))
    if body_dead == False:
        b = surface.blit(body, (body_x, body_y))
    p = surface.blit(pin, (600, pin_y))
    if bullet_out == True:
        for k in bullets:
            k[0] = k[0] - 2
        bull_x -=2
        if kill == False:
            bull_y= p.topleft[1]
            kill = True
        for bulleting in bullets:
            bullet_blits.append(surface.blit(bull, (bulleting[0], bulleting[1])))
        for bullet in bullet_blits:
            if bullet.colliderect(b):
                body_dead = True
                kill = False
                loaded = True
                bull_x = 600
                body_x = 200
                body_y = random.randint(100, 500)
                body_dead = False
            
        for bulletq in bullets[:]:
            if bulletq[0] < 0:
                bullets.remove(bulletq)
    pin_y += pin_vel
    if pin_y > 500:
        pin_vel = -pin_vel
    if pin_y <=0:
        pin_vel = -pin_vel
    if b.colliderect(p):
        body_x = random.randint(0, 500)
        body_y = random.randint(0, 400)
    if len(bullet_blits)>10:
        bullet_blits.pop(0)
    pygame.display.update()
    