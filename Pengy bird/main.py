import pygame, sys
import time
import random

pygame.init()

width, height = 800, 600
pipe_width = 100
pipe_height = 400
screen = pygame.display.set_mode((width, height))
#images
pygame.display.set_caption("Pengy bird")

BG = pygame.transform.scale(pygame.image.load("background.jpeg"), (width, height))
game_over_BG = pygame.transform.scale(pygame.image.load("gameover.png"), (350, 350))





#game variables
current_score = 0
high_score = 0
text_font = pygame.font.SysFont('Showcard Gothic', 40)

#bird height and width
penguin_width = 55
penguin_height = 40

#bird variables
penguin_jump = -5 #velocity of jump 
gravity = 0.4


floor_y = height * 1 # stops going through floor

#pipe variables
pipe_pairs = []

for i in range(1,6):
    top_pipe = pygame.image.load(f"Pipe{i}Top.png")
    top_pipe = pygame.transform.scale(top_pipe, (pipe_width, pipe_height))
    bottom_pipe = pygame.image.load(f"Pipe{i}Bottom.png")
    bottom_pipe = pygame.transform.scale(bottom_pipe, (pipe_width, pipe_height))

    pipe_pairs.append((top_pipe, bottom_pipe))

pipe_spawner = pygame.USEREVENT
pygame.time.set_timer(pipe_spawner, 1500)

player_in = pygame.image.load("flapinpenguin.png")
player_in = pygame.transform.scale(player_in, (penguin_width, penguin_height))

player_out = pygame.image.load("flapoutpenguin.png")
player_out = pygame.transform.scale(player_out, (penguin_width, penguin_height))


class Penguin (pygame.Rect):
    def __init__(self):
        pygame.Rect.__init__(self,400,300,penguin_width,penguin_height)
        self.image = [player_in,player_out]
        self.index = 0
        self.timer = 0
        self.velocity_y = 0

        
    def penguin_images(self):
        self.timer += 1

        if self.timer >= 5:
            self.index = (self.index + 1) % len(self.image)
            self.timer = 0
        return self.image[self.index]


player = Penguin()


def jump():
    player.velocity_y += gravity
    player.y += player.velocity_y
    
    if player.y + player.height > floor_y:
        player.y = floor_y - player.height


def draw():
    screen.blit(BG, (0, 0))
    screen.blit(player.image, (player.x, player.y))
    pygame.display.update()


#pipe functions for spawning pipes

def create_new_pipe():
    gap_size = 150
    pipe_x = width + 100
    gap_y = random.randint(100,height-100-gap_size)

    top_pipe,bottom_pipe = random.choice(pipe_pairs)
    new_top_pipe = top_pipe.get_rect(midbottom=(pipe_x, gap_y))

    new_bottom_pipe = bottom_pipe.get_rect(midtop=(pipe_x, gap_y + gap_size))

    return [(top_pipe,new_top_pipe),(bottom_pipe,new_bottom_pipe)]

def move_pipes(all_pipes):
    for pipe in all_pipes:
        pipe[1].centerx -= 5
    return all_pipes

def draw_pipes(all_pipes):
    for img, rect in all_pipes:
        screen.blit(img, rect) #draws pipe images that are chosen randomly

def collisions(all_pipes):
    for pipe in all_pipes:
        if player.colliderect(pipe[1]):
            print ("collide")
            return False
    if player.top <= -100 or player.bottom >= 600:
        return False
    return True

def score_display(current_score, high_score,game_state):
    if game_state:
        score = text_font.render('Score:' + str(int(current_score)),True,(255,255,255))

        score_rect = score.get_rect(center=(600,50))
        screen.blit(score, score_rect)
    else:
        display_high_score = text_font.render(str(int(high_score)),True,(0,0,0))
        high_score_rect = display_high_score.get_rect(center=(470,410))
        screen.blit(display_high_score, high_score_rect)


        display_current_score = text_font.render(str(int(current_score)),True,(0,0,0))
        current_score_rect = display_current_score.get_rect(center=(470,340))
        screen.blit(display_current_score, current_score_rect)


def main():
    global current_score,high_score
    BG_position = 0
    BG_movement = -1




    run = True
    clock = pygame.time.Clock()

    pipes = []
    game_state = False


    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False 
                break
            if event.type == pipe_spawner and game_state:
                pipes.extend(create_new_pipe())
                print(pipes)
        if game_state:

            #background movement
            BG_position += BG_movement
            if BG_position <= -width:
                BG_position = 0
                

            
            screen.blit(BG, (BG_position, 0))
            screen.blit(BG, (BG_position+width, 0))

            #player movement
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                player.velocity_y = penguin_jump

            #pipes movement
            pipes = move_pipes(pipes)
            draw_pipes(pipes)
            score_display(current_score, high_score, game_state)
            current_score += 0.01
            #game_state turns false if a collisions is detected
            #pipes are cleared and player can no longer move until game is restarted
            if not collisions(pipes):
                game_state = False
                if current_score > high_score:
                    high_score = int(current_score)
                pipes = []   

            
            jump()
            current_image = player.penguin_images()
            screen.blit(current_image, (player.x, player.y))
        else:
            screen.blit(BG,(0,0))
            screen.blit(game_over_BG,(225,140))
            score_display(current_score,high_score,game_state)
            keys = pygame.key.get_pressed()
            if keys[pygame.K_e]:
                player.x,player.y = 400,300
                player.velocity_y = 0
                current_score = 0
                game_state = True



        pygame.display.update()
        clock.tick(60)
    pygame.quit()

if __name__ == "__main__":
    main()