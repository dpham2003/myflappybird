import pygame
from random import randint

pygame.init()
screen = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Flappy Bird")
running = True
green = (0, 200, 0)
blue = (0, 0, 255)
red = (255, 0, 0)
BLACK = (0, 0, 0)
yellow = (255, 255, 0)

clock = pygame.time.Clock()

TUBE_WIDTH = 50
TUBE_Gap = 150

tube1_x = 600
tube2_x = 800
tube3_x = 1000

tube1_height = randint(100, 400)
tube2_height = randint(100, 400)
tube3_height = randint(100, 400)

tube_VELOCITY = 3

BIRD_WIDTH = 30
BIRD_HEIGHT = 30
Bird_x = 50
bird_y = 300

bird_velocity = 0
GRAVITY = 0.5

score = 0
font = pygame.font.SysFont('sans', 40)

tube1_pass = False
tube2_pass = False
tube3_pass = False

pausing = False

background_image = pygame.image.load("anhBia.png")
bird_image = pygame.image.load("Bird.png")
bird_image = pygame.transform.scale(bird_image, (45, 45))
while  running:
    clock.tick(60)
    screen.fill(green)
    screen.blit(background_image, (0, 0))

    #draw tubes
    tube1_rect = pygame.draw.rect(screen, blue, (tube1_x, 0, TUBE_WIDTH, tube1_height))
    tube2_rect = pygame.draw.rect(screen, blue, (tube2_x, 0, TUBE_WIDTH, tube2_height))
    tube3_rect = pygame.draw.rect(screen, blue, (tube3_x, 0, TUBE_WIDTH, tube3_height))
    #draw bottom tubes
    tube1_rect_inv = pygame.draw.rect(screen, blue, (tube1_x, tube1_height + TUBE_Gap, TUBE_WIDTH, 600 - (tube1_height + TUBE_Gap)))
    tube2_rect_inv = pygame.draw.rect(screen, blue, (tube2_x, tube2_height + TUBE_Gap, TUBE_WIDTH, 600 - (tube2_height + TUBE_Gap)))
    tube3_rect_inv = pygame.draw.rect(screen, blue, (tube3_x, tube3_height + TUBE_Gap, TUBE_WIDTH, 600 - (tube3_height + TUBE_Gap)))


    #move tubes
    tube1_x -= tube_VELOCITY
    tube2_x -= tube_VELOCITY
    tube3_x -= tube_VELOCITY
    #draw sand
    sand_rect = pygame.draw.rect(screen, yellow, (0, 599, 400, 20))

    #draw sky
    sky_rect = pygame.draw.rect(screen, yellow, (0, 0, 400, 1))

    #draw bird
    #bird_rect = pygame.draw.rect(screen, red, (Bird_x, bird_y, BIRD_WIDTH, BIRD_HEIGHT))
    bird_rect = screen.blit(bird_image, (Bird_x, bird_y))

    #bird gravity
    bird_y += bird_velocity
    bird_velocity += GRAVITY

    



    #reset tubes
    if tube1_x < -TUBE_WIDTH:
        tube1_x = 550
        tube1_height = randint(100, 400)
        tube1_pass = False
    if tube2_x < -TUBE_WIDTH:
        tube2_x = 550
        tube2_height = randint(100, 400)
        tube2_pass = False
    if tube3_x < -TUBE_WIDTH:
        tube3_x = 550
        tube3_height = randint(100, 400)
        tube3_pass = False
    
    #add score
    score_text = font.render("score: " + str(score), True, BLACK )
    screen.blit(score_text, (3, 3))

    #update score

    if tube1_x + TUBE_WIDTH <= Bird_x and tube1_pass == False:
        score += 1
        tube1_pass= True
    if tube2_x + TUBE_WIDTH <= Bird_x and tube2_pass == False:
        score += 1  
        tube2_pass = True
    if tube3_x + TUBE_WIDTH <= Bird_x and tube3_pass == False:
        score += 1 
        tube3_pass = True

    #collision detection
    for tube in [tube1_rect, tube2_rect, tube3_rect, tube1_rect_inv, tube2_rect_inv, tube3_rect_inv, sand_rect, sky_rect]:
        if bird_rect.colliderect(tube):
            pausing = True
            tube_VELOCITY = 0
            bird_velocity = 0
            game_over_text = font.render("Game Over!", True, BLACK)
            screen.blit(game_over_text, (110, 200))
            score_text = font.render("Final Score: " + str(score), True, BLACK)
            screen.blit(score_text, (110, 250))
            space_text = font.render("Press SPACE to Continue", True, BLACK)
            screen.blit(space_text, (10, 300))



    #event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                #reset game
                if pausing == True:
                    bird_y = 350
                    tube_VELOCITY = 3
                    score = 0
                    tube1_x = 600
                    tube2_x = 800
                    tube3_x = 1000
                    pausing = False
                


            bird_velocity = 0
            bird_velocity -= 8

    pygame.display.flip()

pygame.quit()
