import pygame
import random
pygame.init()
screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("whack-a-mole OOP")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48) #load default font

#sound variables
hit = pygame.mixer.Sound("hit.WAV")
miss = pygame.mixer.Sound("miss.WAV")
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

running = True


class Gopher:
    def __init__(self):
        self.circx = random.randrange(100, 700)
        self.circy = random.randrange(100, 700)
        self.clicked = False
        self.drawn = False
        self.red = random.randrange(20, 250)
        self.blue = random.randrange(20, 250)
        self.green = random.randrange(20, 250)
        self.outline = False
        self.score = 0
        self.ticker = 0
    def draw(self, screen):
        if self.drawn:
            pygame.draw.circle(screen, (self.red, self.blue, self.green), (self.circx, self.circy), 50)
        if self.outline:
            pygame.draw.circle(screen, (255,255,255), (self.circx, self.circy), 50, 3)
    def update(self):
        self.ticker += 1
        if self.drawn and self.ticker > 50:
            self.drawn = False
            self.ticker = 0
            self.circx = random.randrange(100, 700)
            self.circy = random.randrange(100, 700)
            self.red = random.randrange(20, 250)
            self.blue = random.randrange(20, 250)
            self.green = random.randrange(20, 250)
            self.outline = False
        elif self.drawn == False and self.ticker >10: #if circle isn't there and ticker runs out, draw it
            self.drawn = True
            self.ticker = 0
    def collision(self, mx, my):
        #use distance formula to check if we've clicked inside the circle
        if(mx-self.circx)**2 + (my-self.circy)**2 <=50**2:
            if self.outline == False: #onlt add score once
                self.score+=1
                print(self.score)
                hit.play()
            self.ticker = 0 #reset ticker to 0 so circle stays put for a second
            self.outline = True
        else:
            miss.play()
            self.score-=1
            
# moles = []
# for i in range (50):
#     moles.append(Gopher())
moles = Gopher()
mole2 = Gopher()
            
        

while running:
    #input section
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.MOUSEBUTTONDOWN and moles.drawn == True:
            mx , my = pygame.mouse.get_pos()
            moles.collision(mx, my)
        if event.type == pygame.MOUSEBUTTONDOWN and mole2.drawn == True:
            mx2 , my2 = pygame.mouse.get_pos()
            mole2.collision(mx2, my2)
            
            
    #update section-----------------------
    moles.update()
    mole2.update()
    
    #draw section-----------------------
    screen.fill((20,20,20))
    score_text = font.render("Score: " + str(moles.score+mole2.score), True, (255, 255, 255))
    screen.blit(score_text, (20, 20))
    moles.draw(screen)
    mole2.draw(screen)
    pygame.display.flip()
    
pygame.quit()
    
