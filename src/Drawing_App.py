import pygame as pg


def draw():
    s
    
def loop():
    pg.init()
    screen1 = pg.display.set_mode((400, 400))

    loop = 1
    while loop:
        #check interactions
        for event in pg.event.get():
            if event.type == pg.QUIT:
                loop = 0
    pg.quit()    
loop()