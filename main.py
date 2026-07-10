from pygame import * # type: ignore

init() # type: ignore

class GameSprite(sprite.Sprite): # type: ignore
    def __init__(self, player_image, player_x, player_y, player_speed, width, height):
        super().__init__()

        self.image = transform.scale(image.load(player_image), (width, height)) # type: ignore
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_r(self):
        keys = key.get_pressed() # type: ignore
        if keys[K_UP] and self.rect.y > 5: # type: ignore
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - self.rect.height: # type: ignore
            self.rect.y += self.speed

    def update_l(self):
        keys = key.get_pressed() # type: ignore
        if keys[K_w] and self.rect.y > 5: # type: ignore
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - self.rect.height: # type: ignore
            self.rect.y += self.speed

back = (255, 255, 255)

win_width = 700
win_height = 500

window = display.set_mode((win_width, win_height)) # type: ignore
display.set_caption("Ping Pong") # type: ignore

clock = time.Clock() # type: ignore
FPS = 60

racket1 = Player("racket.png", 30, 180, 6, 25, 120)
racket2 = Player("racket.png", 645, 180, 6, 25, 120)

ball = GameSprite("tenis_ball.png", 325, 225, 0, 40, 40)

speed_x = 5
speed_y = 5

font.init() # type: ignore
game_font = font.Font(None, 50) # type: ignore

lose1 = game_font.render("PLAYER 1 LOSE!", True, (255, 0, 0))
lose2 = game_font.render("PLAYER 2 LOSE!", True, (255, 0, 0))

game = True
finish = False

while game:

    for e in event.get(): # type: ignore
        if e.type == QUIT: # type: ignore
            game = False

    if not finish:

        window.fill(back)

        racket1.update_l()
        racket2.update_r()

        # gerakkan bola
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        # tabrak paddle
        if ball.rect.colliderect(racket1.rect):
            speed_x *= -1

        if ball.rect.colliderect(racket2.rect):
            speed_x *= -1

        # tabrak atas bawah
        if ball.rect.y <= 0 or ball.rect.y >= win_height - ball.rect.height:
            speed_y *= -1

        # player kalah
        if ball.rect.x <= 0:
            finish = True
            window.blit(lose1, (170, 220))

        if ball.rect.x >= win_width - ball.rect.width:
            finish = True
            window.blit(lose2, (170, 220))

        racket1.reset()
        racket2.reset()
        ball.reset()

    display.update() # type: ignore
    clock.tick(FPS)
