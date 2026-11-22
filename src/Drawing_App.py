import pygame as pg
import pygame_gui as gui

class App:

    def __init__(self):
        pg.init()
        self.screen1 = pg.display.set_mode((1000,800))
        self.clock = pg.time.Clock()

        self.manager = gui.UIManager((1000, 800))
        self.last_pos = None
        self.pen_color = (255, 255, 255)

        self.running = True


    def events(self):

        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False

            self.manager.process_events(event)
            if event.type == gui.UI_COLOUR_PICKER_COLOUR_PICKED:
                self.pen_color = event.colour

    def draw(self):
        pen_pos = pg.mouse.get_pos()
        pen_pressed = pg.mouse.get_pressed()

        if pen_pressed[0]:
            if self.last_pos:
                pg.draw.line(self.screen1, self.pen_color,
                              self.last_pos, self.pen_pos, 1)
                self.last_pos = pen_pos
            else:
                self.last_pos = None

    def loop(self):
        while self.running:
            time_delta = self.clock.tick(60) / 1000

            self.events()
            self.draw()

            self.manager.update(time_delta)
            self.manager.draw_ui(self.screen1)

            pg.display.flip()
        pg.quit()

    def wheel():
        picker = gui.windows.UIColourPickerDialog(
            pg.rect(200, 100, 400, 400), manager, 
            initial_colour=pen_colour
        )

    def loop():
        pg.init()

        screen1 = pg.display.set_mode((1000,800))
        clock = pg.time.Clock()

        manager = gui.UIManager((1000, 800))
        last_pos = None
        pen_color = (255, 255, 255)

        loop = 1
        while loop:
            #check interactions
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    loop = 0

            if event.type == gui.UI_COLOUR_PICKER_COLOUR_PICKED:
                pen_color = event.colour

            pen_pos = pg.mouse.get_pos()
            pen_pressed = pg.mouse.get_pressed()

            if pen_pressed[0]:
                if last_pos:
                    pg.draw.line(screen1, pen_color, last_pos, pen_pos, 1)

                last_pos = pen_pos
            else:
                last_pos = None

            pg.display.flip()
            clock.tick(120)

        pg.quit()    

App.loop()