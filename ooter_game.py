from pygame import *
from random import randint

init()
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Шутер")
background = transform.scale(image.load("galaxy.jpg"), (win_width, win_height))

mixer.music.load("space.ogg")
mixer.music.play()
font.init()
font1 = font.Font(None, 36)

score = 0
lost = 0

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, size_x=65, size_y=65):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed
    def fire(self):
        bullet = Bullet("bullet.png", self.rect.centerx - 7, self.rect.top, 15, 15, 20)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(5,  win_width - 80)
            self.rect.y = -65
            self.speed = randint(1, 4)
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

ship = Player("rocket.png", 5, win_height - 80, 10)

monsters = sprite.Group()
for i in range(5):
    monster = Enemy("ufo.png", randint(5, win_width - 80), -65, randint(1, 4))
    monsters.add(monster)
bullets = sprite.Group()
fire_sound = mixer.Sound("fire.wav")
clock = time.Clock()
FPS = 60
game = True
finish = False
lives = 3
max_lives = 3
life_yes = transform.scale(image.load("life_yes.png"), (30, 30))
life_no = transform.scale(image.load("life_no.png"), (30, 30))
font2 = font.Font(None, 80)
win_text = font2.render("ПОБЕДА!", True, (255, 215, 0))
lose_text = font2.render("ПРОИГРЫШ!", True, (255, 50, 50))
win_sound = mixer.Sound("win_sound.wav")
lose_sound = mixer.Sound("lose_sound.wav")

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN and not finish:
            if e.key == K_SPACE:
                fire_sound.play()
                ship.fire()
    
    if not finish:
        window.blit(background, (0, 0))
        ship.update()
        monsters.update()

        ship.reset()
        monsters.draw(window)

        bullets.update() 
        bullets.draw(window)


        collides = sprite.groupcollide(monsters, bullets, True, True)
        hits = sprite.spritecollide(ship, monsters, True)
        for c in collides:
            score += 1
            monster = Enemy("ufo.png", randint(5, win_width - 80), -65, randint(1, 4))
            monsters.add(monster)
        for h in hits:
            lives -= 1
            monster = Enemy("ufo.png", randint(5, win_width - 80), -65, randint(1, 4))
            monsters.add(monster)
        
        if score >= 10:
            finish = True
            mixer.music.stop()
            win_sound.play()
            window.blit(win_text, (200, 200))
        if lost >= 3 or lives <= 0:
            finish = True
            mixer.music.stop()
            lose_sound.play()
            window.blit(lose_text, (180, 200))
        text_score = font1.render("Счет: " + str(score), True, (255, 255, 255))
        text_lost = font1.render("Пропущено: " + str(lost), True, (255, 255, 255))
        for i in range(max_lives):
            if i < lives:
                window.blit(life_yes, (win_width - 40 * (i + 1), 10))
            else:
                window.blit(life_no, (win_width - 40 * (i + 1), 10))
        window.blit(text_score, (10, 10))
        window.blit(text_lost, (10, 45))
    
    display.update()
    clock.tick(FPS)