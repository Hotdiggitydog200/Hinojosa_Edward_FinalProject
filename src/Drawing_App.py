import pygame as pg

def start():

    pg.init()
    screen = pg.display.set_mode((400, 400))
    loop(screen)
    
    
def loop(screen):
    

    loop = 1
    while loop:
        #check interactions
        for event in pg.event.get():
            if event.type == pg.QUIT:
                loop = 0
            if event.type == pg.KEYDOWN:
                if event.type == pg.k_s:
                    pg.image.save(screen, 'image.png')
    pg.quit()    
start()