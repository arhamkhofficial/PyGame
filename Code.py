import pygame
import random
import time

pygame.init()

# Window
width, height = 600, 500
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Catch The Ball - Ultimate Version")

# Fonts
font = pygame.font.SysFont("Arial", 26)
big_font = pygame.font.SysFont("Arial", 45)

# Load images
circle_img = pygame.image.load("ball.jpg")
circle_img = pygame.transform.scale(circle_img, (30, 30))

rect_img = pygame.image.load("rectangle.png")
rect_img = pygame.transform.scale(rect_img, (80, 20))

background_img = pygame.image.load("background.jpg")
background_img = pygame.transform.scale(background_img, (width, height))

# Sounds (optional)
# Uncomment if you have sound files
# catch_sound = pygame.mixer.Sound("catch.wav")
# miss_sound = pygame.mixer.Sound("miss.wav")

# Paddle
rect_w = 80
rect_h = 20
rect_x = width // 2
rect_y = height - 40
paddle_speed = 6

# Ball
ball_x = random.randint(0, width-30)
ball_y = 0
ball_speed = 5
ball_color = (255,0,0)

# Game variables
score = 0
lives = 5
level = 1
running = True
paused = False
game_over = False
game_started = False

clock = pygame.time.Clock()

# Countdown function
def countdown():
    for i in range(3,0,-1):
        screen.fill((0,0,0))
        text = big_font.render(str(i), True, (255,255,255))
        screen.blit(text,(280,220))
        pygame.display.update()
        time.sleep(1)
    screen.fill((0,0,0))
    go_text = big_font.render("GO!", True, (0,255,0))
    screen.blit(go_text,(260,220))
    pygame.display.update()
    time.sleep(1)

# Reset ball
def reset_ball():
    global ball_x, ball_y, ball_speed
    ball_x = random.randint(0,width-30)
    ball_y = 0
    ball_speed = random.randint(4, 6) + level

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_started:
                game_started = True
                countdown()
            if event.key == pygame.K_p:
                paused = not paused
            if event.key == pygame.K_r and game_over:
                score = 0
                lives = 5
                level = 1
                paddle_speed = 6
                game_over = False
                reset_ball()
                countdown()

    keys = pygame.key.get_pressed()

    if not game_started:
        screen.fill((0,0,0))
        text = big_font.render("Press SPACE to Start", True, (255,255,255))
        screen.blit(text,(120,220))
        pygame.display.update()
        continue

    if paused:
        pause_text = big_font.render("PAUSED", True, (255,255,0))
        screen.blit(pause_text,(240,220))
        pygame.display.update()
        continue

    if game_over:
        screen.fill((0,0,0))
        over_text = big_font.render("GAME OVER", True, (255,0,0))
        score_text = font.render(f"Final Score: {score}", True, (255,255,255))
        restart_text = font.render("Press R to Restart", True, (255,255,255))
        screen.blit(over_text,(180,200))
        screen.blit(score_text,(220,260))
        screen.blit(restart_text,(180,300))
        pygame.display.update()
        continue

    # Paddle movement
    if keys[pygame.K_LEFT]:
        rect_x -= paddle_speed
    if keys[pygame.K_RIGHT]:
        rect_x += paddle_speed
    rect_x = max(0, min(width-rect_w, rect_x))

    # Ball movement
    ball_y += ball_speed

    # Catch
    if rect_y <= ball_y <= rect_y+rect_h and rect_x <= ball_x <= rect_x+rect_w:
        score += 1
        # paddle speed increases with level
        paddle_speed = 6 + score//5
        # ball color change
        ball_color = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
        # catch sound optional
        # catch_sound.play()
        reset_ball()
        # Level up every 5 points
        if score % 5 == 0:
            level += 1

    # Miss
    if ball_y > height:
        lives -= 1
        # miss sound optional
        # miss_sound.play()
        reset_ball()
        if lives == 0:
            game_over = True

    # Background color change every level
    if level % 2 == 0:
        screen.fill((30,30,80))
    else:
        screen.blit(background_img,(0,0))

    # Draw paddle and ball
    screen.blit(rect_img,(rect_x,rect_y))
    pygame.draw.circle(screen,ball_color,(ball_x,ball_y),15)

    # Display score, lives, level
    score_text = font.render(f"Score: {score}", True, (255,255,255))
    lives_text = font.render(f"Lives: {lives}", True, (255,255,255))
    level_text = font.render(f"Level: {level}", True, (0,255,0))
    screen.blit(score_text,(10,10))
    screen.blit(lives_text,(10,40))
    screen.blit(level_text,(10,70))

    pygame.display.update()

pygame.quit()