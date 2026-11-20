import pygame as pg


def draw():
    s
    
def loop():
    pg.init()

    screen1 = pg.display.set_mode((400, 400))
    clock = pg.time.Clock()

    last_pos = None
    loop = 1
    while loop:
        #check interactions
        for event in pg.event.get():
            if event.type == pg.QUIT:
                loop = 0

        pen_pos = pg.mouse.get_pos()
        pen_pressed = pg.mouse.get_pressed()

        if pen_pressed[0]:
            if last_pos:
                pg.draw.line(screen1, (255, 255, 255), last_pos, pen_pos, 1)

            last_pos = pen_pos
        else:
            last_pos = None


        pg.display.flip()
        clock.tick(120)

    pg.quit()    

loop()