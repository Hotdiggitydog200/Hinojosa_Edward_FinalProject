import pygame as pg

def start():
    pg.init()
    screen = pg.display.set_mode((400, 400))
    loop()
    
def loop():
    loop = 1
    while loop:
        #check interactions
        for event in pg.event.get():
            event.type == pg.QUIT:
            loop = 0

start()