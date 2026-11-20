import pygame as pg


def draw():
    s
    
def loop():
    pg.init()

    screen1 = pg.display.set_mode((400, 400))
    clock = pg.time.Clock()

    loop = 1
    while loop:
        #check interactions
        for event in pg.event.get():
            if event.type == pg.QUIT:
                loop = 0

        pen_pos = pg.mouse.get_pos()
        pen_pressed = pg.mouse.get_pressed()

        if pen_pressed[0]:
            pg.draw.circle(screen1, (255, 255, 255), pen_pos, 5)

        pg.display.flip()
        clock.tick(60)

    pg.quit()    

loop()