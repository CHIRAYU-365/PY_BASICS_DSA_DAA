import pygame,random,sys

pygame.init()
W,H=900,550
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("2D Engine Core")
clock=pygame.time.Clock()
font=pygame.font.SysFont(None,32)
big=pygame.font.SysFont(None,56)

MENU,PLAY,PAUSE,OVER=0,1,2,3
state=MENU

player=pygame.Rect(60,H//2,40,40)
vel=5
bullets=[]
enemies=[]
enemy_speed=3
spawn_delay=60
spawn_timer=0
score=0
lives=3

def reset():
    global bullets,enemies,score,lives,enemy_speed,spawn_delay,state
    bullets=[]
    enemies=[]
    score=0
    lives=3
    enemy_speed=3
    spawn_delay=60
    player.x=60
    player.y=H//2
    state=PLAY

def draw_text(text,x,y,f):
    screen.blit(f.render(text,True,(255,255,255)),(x,y))

def spawn_enemy():
    y=random.randint(0,H-40)
    enemies.append(pygame.Rect(W,y,40,40))

def move_player(keys):
    if keys[pygame.K_w] and player.y>0: player.y-=vel
    if keys[pygame.K_s] and player.y<H-player.height: player.y+=vel
    if keys[pygame.K_a] and player.x>0: player.x-=vel
    if keys[pygame.K_d] and player.x<W-player.width: player.x+=vel

def update_bullets():
    for b in bullets[:]:
        b.x+=8
        if b.x>W: bullets.remove(b)

def update_enemies():
    global lives,state
    for e in enemies[:]:
        e.x-=enemy_speed
        if e.x<0:
            enemies.remove(e)
            lives-=1
            if lives<=0: state=OVER
        if e.colliderect(player):
            state=OVER

def handle_collisions():
    global score
    for b in bullets[:]:
        for e in enemies[:]:
            if b.colliderect(e):
                bullets.remove(b)
                enemies.remove(e)
                score+=10
                break

def difficulty_scale():
    global enemy_speed,spawn_delay
    if score%100==0 and score>0:
        enemy_speed+=1
        spawn_delay=max(20,spawn_delay-5)

def draw_game():
    screen.fill((15,15,15))
    pygame.draw.rect(screen,(0,200,0),player)
    for b in bullets:
        pygame.draw.rect(screen,(255,255,0),b)
    for e in enemies:
        pygame.draw.rect(screen,(200,50,50),e)
    draw_text(f"Score: {score}",10,10,font)
    draw_text(f"Lives: {lives}",10,40,font)

def draw_menu():
    screen.fill((0,0,0))
    draw_text("2D GAME ENGINE",W//2-160,H//2-80,big)
    draw_text("Press ENTER to Start",W//2-140,H//2,font)

def draw_pause():
    draw_text("PAUSED",W//2-60,H//2,big)

def draw_over():
    screen.fill((0,0,0))
    draw_text("GAME OVER",W//2-120,H//2-60,big)
    draw_text(f"Final Score: {score}",W//2-110,H//2,font)
    draw_text("Press R to Restart",W//2-130,H//2+50,font)

running=True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type==pygame.KEYDOWN:
            if state==MENU and event.key==pygame.K_RETURN:
                reset()
            if state==PLAY and event.key==pygame.K_SPACE:
                bullets.append(pygame.Rect(player.right,player.centery-4,10,8))
            if event.key==pygame.K_p and state==PLAY:
                state=PAUSE
            elif event.key==pygame.K_p and state==PAUSE:
                state=PLAY
            if state==OVER and event.key==pygame.K_r:
                reset()

    keys=pygame.key.get_pressed()

    if state==MENU:
        draw_menu()

    elif state==PLAY:
        move_player(keys)
        update_bullets()
        update_enemies()
        handle_collisions()
        difficulty_scale()
        spawn_timer+=1
        if spawn_timer>=spawn_delay:
            spawn_enemy()
            spawn_timer=0
        draw_game()

    elif state==PAUSE:
        draw_game()
        draw_pause()

    elif state==OVER:
        draw_over()

    pygame.display.update()
