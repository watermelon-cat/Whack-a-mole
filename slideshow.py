import pygame
import random
pygame.init()
screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("whack-a-mole")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48) #load default font

#sound variables
hit = pygame.mixer.Sound("hit.WAV")
miss = pygame.mixer.Sound("miss.WAV")
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

#gopher pic
gopher = pygame.image.load("gopher.png")

running = True
#game variables
circx = random.randrange(100, 700)
circy = random.randrange(100, 700)
clicked = False
drawn = False
red = random.randrange(20, 250)
blue = random.randrange(20, 250)
green = random.randrange(20, 250)
ticker = 0
score = 0
outline = False

while running: #Game loop$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    
    #input section
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    if event.type == pygame.MOUSEBUTTONDOWN and drawn: #check if mouse clicked and circle is drawn
        mx, my = pygame.mouse.get_pos() #get and store mouse position
        
        #use distance formula to check if we've clicked inside the circle
        if(mx-circx)**2 + (my-circy)**2 <=50**2:
            if outline == False: #onlt add score once
                score+=1
                print(score)
                hit.play()
            ticker = 0 #reset ticker to 0 so circle stays put for a second
            outline = True
        else:
            miss.play()
            score-=1
    
    #update section---------------------
    ticker+=1 #increment the ticker
    
    #print(ticker)
    if drawn and ticker > 50: #if circle is drawn and ticker runs out, stop drawing
        drawn = False
        ticker = 0
        circx = random.randrange(100, 700)
        circy = random.randrange(100, 700)
        red = random.randrange(20, 250)
        blue = random.randrange(20, 250)
        green = random.randrange(20, 250)
        outline = False
    elif drawn == False and ticker >10: #if circle isn't there and ticker runs out, draw it
        drawn = True
        ticker = 0
        
    #draw section------------
    screen.fill((20, 20,20))
    score_text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(score_text, (20, 20))
    if drawn:
        pygame.draw.circle(screen, (red, blue, green), (circx, circy), 50)
    if outline:
        pygame.draw.circle(screen, (255,255,255), (circx, circy), 50, 3)
    pygame.display.flip()

pygame.quit()
