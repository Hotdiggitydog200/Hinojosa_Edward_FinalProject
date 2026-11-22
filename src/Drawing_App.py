import pygame as pg
import pygame_gui as gui

class App:

    def __init__(self):
        pg.init()
        self.screen1 = pg.display.set_mode((1000,800))
        self.clock = pg.time.Clock()

        self.manager = gui.UIManager((1000, 800))
        self.last_pos = None
        self.pen_color = pg.Color(255, 255, 255)

        self.running = True
        self.color_button = gui.elements.UIButton(relative_rect=pg.Rect(10, 10, 120, 40),
                                                   text="color", manager=self.manager)
        self.picker_open = False


    def events(self):

        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False

            self.manager.process_events(event)

            if event.type == gui.UI_BUTTON_PRESSED:

                if event.ui_element == self.color_button:
                    self.color_picker = gui.windows.UIColourPickerDialog(pg.Rect
                                                        (200, 100, 400, 400),
                                                        self.manager, 
                                                        initial_colour=self.pen_color)
                    self.picker_open = True

            if event.type == gui.UI_COLOUR_PICKER_COLOUR_PICKED:
                self.pen_color = event.colour
                self.picker_open = False

            if event.type == gui.UI_WINDOW_CLOSE:
                if event.ui_element == self.color_picker:
                    self.picker_open = False

    def draw(self):
        pen_pos = pg.mouse.get_pos()
        pen_pressed = pg.mouse.get_pressed()

        if self.picker_open:
            self.last_pos = None
            return

        if pen_pressed[0]:
            if self.last_pos:
                pg.draw.line(self.screen1, self.pen_color,
                              self.last_pos, pen_pos, 1)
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
    
start_app = App()
start_app.loop()