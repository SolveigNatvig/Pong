# Importerer biblioteket
import pygame
#import sys
import random
import math

# Konstanter
WIDTH = 600  # bredden av vinduet
HEIGHT = 400 # høyden til vinduet
SIZE = (WIDTH, HEIGHT) # størrelsen til vinduet

FPS = 60 # frames per second (bilder per sekund)

# Farger (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
MINFARGE = (100, 200, 50)

# Initiere pygame
pygame.init()

# Lyd
kollisjonslyd = pygame.mixer.Sound('lydPong.ogg')
lyd2 = pygame.mixer.Sound('cLyd.ogg')
fanfare = pygame.mixer.Sound('fanfare.ogg')
boo = pygame.mixer.Sound('boo.ogg')


# Lager en overflate (surface) vi kan tegne på
surface = pygame.display.set_mode(SIZE)

# Lager en klokke
clock = pygame.time.Clock()

#henter font
font = pygame.font.SysFont('Arial', 20)

# funksjon som tegner score til skjermen
def tegnScore():
    scoreLeft = font.render(f'Score:{spiller1.score}', True, (0, 0, 0)) #tekst, alias, farge
    surface.blit(scoreLeft, (10, 20))
    
    scoreRight = font.render(f'Score:{spiller2.score}', True, (0 ,0 ,0))
    
    # henter rektangelet fra tekstbildet
    scoreRightRect = scoreRight.get_rect()
    surface.blit(scoreRight, (WIDTH - scoreRightRect.width - 10, 20))

#funksjon som skriver tekst til vinnerne
def tegnTekst(text, x, y, farge, fontSize):
    
    #henter font
    font = pygame.font.SysFont('Arial', fontSize)
    
    # Lager et tekstbilde
    textImg = font.render(text, True, farge)
    
    # henter rektangelet til tekstboksen
    textRect = textImg.get_rect()
    
    # setter i vinduet
    surface.blit(textImg, (x - textRect.width//2, y - textRect.height//2))
    
    

# Klasse for rektangler
class Rektangel:
    # Konstruktør
    def __init__(self, x, y, w, h, farge):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.farge = farge
        
        # Hastighet/fart
        self.speed = 5
        self.vx = 0
        self.vy = 0
        
        self.score = 0
        
    # Metode som tegner figuren
    def draw(self):
        rect = pygame.Rect(self.x, self.y, self.w, self.h)
        pygame.draw.rect(surface, self.farge, rect)
        
    # Metode som oppdaterer posisjonen til figuren
    def update(self):
        # Endrer posisjonen til rektangelet
        self.x += self.vx
        self.y += self.vy
        
        # Sjekker kollisjon med høyre side
        if self.x + self.w >= WIDTH:
            # Endrer retning på hastigheten
            self.vx *= -1
            self.x = WIDTH - self.w
            #self.farge = nyFarge()
        
        # Sjekker kollisjon med venstre side
        if self.x <= 0:
            self.vx *= -1
            self.x = 0
            #self.farge = nyFarge()
         
         
         
        # Sjekket kollisjonen oppover og nedover
        if self.y + self.h >= HEIGHT:
            self.vy *= -1
            self.y = HEIGHT - self.h
            
        if self.y <= 0:
            self.vy *= -1
            self.y = 0
                
            
    
   
            
# Lager en subklasse som arver fra rektangel          
class VenstrePaddle(Rektangel):
    def __init__(self, x, y, w, h, farge):
        super().__init__(x, y, w, h, farge)
        
    
     # Metode som håndterer tastaturinput
    def move(self):
        # Nullstiller farten
        self.vy = 0
        
        # henter tastene fra tastaturet som trykkes
        keys = pygame.key.get_pressed()
        
        # sjekker om tasten w er trykket på
        if keys[pygame.K_w]:
            self.vy = -self.speed
            #self.y = self.speed
            
        # sjekker om tasten "s" er trykket på
        if keys[pygame.K_s]:
            self.vy = self.speed
            
            
            
# Lager en subklasse som arver fra rektangel          
class HoyrePaddle(Rektangel):
    def __init__(self, x, y, w, h, farge):
        super().__init__(x, y, w, h, farge)
        
    
     # Metode som håndterer tastaturinput
    def move(self):
        # Nullstiller farten
        self.vy = 0
        
        # henter tastene fra tastaturet som trykkes
        keys = pygame.key.get_pressed()
        
        # sjekker om tasten piltast opp er trykket på
        if keys[pygame.K_UP]:
            self.vy = -self.speed
            #self.y = self.speed
            
        # sjekker om tasten pultast ned er trykket på
        if keys[pygame.K_DOWN]:
            self.vy = self.speed
    
    

# Klasse for sirkler
class Sirkel:
    def __init__(self, x, y, r, farge):
        self.x = x
        self.y = y
        self.r = r
        self.farge = farge
        
        self.vx = 6
        self.vy = 5
        
        
    def draw(self):
        sentrum = (self.x, self.y) # tuple med sentrum i sirkelen
        #circle(surface, color, center, radius)
        pygame.draw.circle(surface, self.farge, sentrum, self.r)
        
        
    def update(self, spiller1, spiller2):
        
        # Oppdaterer posisjonen fra farten
        self.x += self.vx
        self.y += self.vy
        
        """
        # Sjekker kollisjon med høyre vegg
        if self.x + self.r >= WIDTH:
            self.vx *= -1
            self.x = WIDTH - self.r
           
        # Sjekker kollisjon med venstre vegg
        if self.x - self.r <= 0:
            self.vx *= -1
            self.x = self.r
            
        """
            
        # Sjekker kollisjon med topp
        if self.y - self.r <= 0:
            self.vy *= -1
            self.y = self.r
            
        # Sjekker kollisjon med bunn
        if self.y + self.r >= HEIGHT:
            self.vy *= -1
            self.y = HEIGHT - self.r
        
            
            



# Funksjon som lager en ny tilfeldig farge
def nyFarge():
    R = random.randint(0, 255)
    G = random.randint(0, 255)
    B = random.randint(0, 255)
    return (R, G, B)

# Lager sirkel objekter
sirkel1 = Sirkel(100, 200, 40, RED)
sirkel2 = Sirkel(300, 50, 20, GREEN)
sirkel3 = Sirkel(50, 300, 10, BLUE)
ball = Sirkel(WIDTH//2, HEIGHT//2, 10, RED)

# Lager liste med sirkler
sirkler = [ball]


# Funksjon som sjekker kollisjon mellom to sirkler
def kollisjonSirkler(sirkel1, sirkel2):
   
   # Bruker pytagoras til å regne ut avstand mellom sirkelsentrumene
    dist2 = (sirkel1.x - sirkel2.x)**2 + (sirkel1.y - sirkel2.y)**2
    dist = math.sqrt(dist2)
    
    # Dersom avstanden mellom sentrum av sirklene er mindre enn summen av radiusene,
    #har vi kollisjon
    
    if dist <= sirkel1.r + sirkel2.r:
        sirkel1.vx *= -1
        sirkel2.vx *= -1
        
        sirkel1.vy *= -1
        sirkel2.vy *= -1
        
        
#funksjon som sjekker kollisjon mellom ball og paddle
def kollisjon(ball, venstreSpiller, hoyreSpiller):
    global gameOver
    global background
    global HP1
    global VP1

    # Venstre:
    if ball.vx < 0:
        if ball.x - ball.r <= venstreSpiller.x + venstreSpiller.w:
            if ball.y + ball.r >= venstreSpiller.y and ball.y - ball.r <= venstreSpiller.y + venstreSpiller.h:
               ball.vx *= -1
               
               # spiller av kollisjonslyd
               kollisjonslyd.play()
               
               
        #sjekker om ballen er utenfor venstre vegg
        if ball.x - ball.r < 0:
            hoyreSpiller.score += 1
            ball.x = WIDTH//2
            ball.y = HEIGHT//2
               
               
               
    #Høyre:
    if ball.vx > 0:
        if ball.x + ball.r >= hoyreSpiller.x: # e3r høyre siden av paddelen 
            if ball.y - ball.r <= hoyreSpiller.y + hoyreSpiller.h and ball.y + ball.r >= hoyreSpiller.y:
                ball.vx *= -1
                
                # spiller av kollisjonslyd
                lyd2.play()
                
            
            # Sjekker omballen er utenfor høyre vegg                
            if ball.x - ball.r > WIDTH:
                venstreSpiller.score += 1 #poeng til venstre spiller
                ball.x = WIDTH//2
                ball.y = HEIGHT//2
                
                
    if venstreSpiller.score >= 5:
        gameOver = True
        #print("venstreSpiller vant!")
        tegnTekst(f"{VP1} vant!", WIDTH//2, HEIGHT//2, RED, 50)
        background = BLACK
        fanfare.play()
        
    elif hoyreSpiller.score >= 5:
        gameOver = True
        #print("hoyreSpiller vant!")
        tegnTekst(f"{HP1} JUKSET!", WIDTH//2, HEIGHT//2, RED, 50)
        background = BLACK
        boo.play()


spiller1 = VenstrePaddle(30, HEIGHT//2, 20, 120, BLACK)
spiller2 = HoyrePaddle(WIDTH-50, HEIGHT//2, 20, 120, BLACK)

HP1 = input('Hvem spiller som høyre spiller?')
VP1 = input('hvem spiller som venstre spiller?')




# Variabel som styrer om spillet skal kjøres
run = True

# variabel so styrer om spillet er ferdig
gameOver = False


background = WHITE

# Spill-løkken
while run:
    # Løkken kjører i korrekt hastighet
    clock.tick(FPS)
    
    # Går gjennom hendelser (events)
    for event in pygame.event.get():
        # Sjekket om vi ønsker å lukke vinduet
        if event.type == pygame.QUIT:
            run = False # Spillet skal avsluttes
        
    # Fyller skjermen med en farge
    surface.fill(background)
    
    
    if ball.x + ball.r == WIDTH:
        spiller1.score += 1
        
    elif ball.x - ball.r == 0:
        spiller2.score += 1
     
    
    if not gameOver: #if gameOver == False:
    
        # Venstre spiller
        spiller1.move()
        spiller1.update()
        spiller1.draw()
        
        
        # Høyre spiller
        spiller2.move()
        spiller2.update()
        spiller2.draw()
        
        ball.update(spiller1, spiller2)
        ball.draw()
    
    
    
    #kollisjon
    kollisjon(ball, spiller1, spiller2)
    
    tegnScore()
    

    
    # Etter vi har tegner alt, "flipper" vi displayet
    pygame.display.flip()


# Avslutter pygame
pygame.quit()
#sys.exit()







