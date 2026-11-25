import pygame as pg
import pygame_gui as gui

class App:

    def __init__(self):
        pg.init()
        self.screen1 = pg.display.set_mode((1000,800), pg.RESIZABLE)
        self.canvas = pg.Surface((1000, 800))
        self.canvas.fill((0, 0, 0))


        self.clock = pg.time.Clock()

        self.manager = gui.UIManager((1000, 800))
        self.last_pos = None
        self.pen_color = pg.Color(255, 255, 255)
        self.pen_size = 1
        self.spacing = 5
        self.to_next = self.spacing

        self.running = True

        self.color_button = gui.elements.UIButton(relative_rect=pg.Rect(10, 10, 120, 40),
                                                   text="color", manager=self.manager)
        
        self.size_slider = gui.elements.UIHorizontalSlider(relative_rect=pg.Rect(10, 60, 200, 30),
                                                      start_value=self.pen_size,
                                                      value_range=(1, 50), manager=self.manager)
        self.clean_button = gui.elements.UIButton(relative_rect=pg.Rect(150, 10, 120, 40), 
                                                 text='clear', manager=self.manager)
        self.spacing_slider = gui.elements.UIHorizontalSlider(relative_rect=pg.Rect(10, 100, 200, 30),
                                                              start_value=self.spacing,
                                                              value_range=(1, 100), manager=self.manager)
        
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
                    
            if event.type == gui.UI_COLOUR_PICKER_COLOUR_PICKED:
                self.pen_color = event.colour

            if event.type == gui.UI_HORIZONTAL_SLIDER_MOVED:
                if event.ui_element == self.size_slider:
                    self.pen_size = event.value
                if event.ui_element == self.spacing_slider:
                    self.spacing = event.value
            if event.type == gui.UI_BUTTON_PRESSED:
                if event.ui_element == self.clean_button:
                    self.canvas.fill((0, 0, 0))

            if event.type == pg.VIDEORESIZE:
                old_canvas = self.canvas
                self.screen1 = pg.display.set_mode((event.w, event.h), pg.RESIZABLE)

                self.canvas = pg.Surface((event.w, event.h))
                self.canvas.fill((0, 0, 0))
                self.canvas.blit(old_canvas, (0, 0))
                self.manager.set_window_resolution((event.w, event.h))
                self.last_pos = None
            
    def draw(self):
        pen_pos = pg.mouse.get_pos()
        pen_pressed = pg.mouse.get_pressed()
        hovering = self.manager.get_hovering_any_element()
        

        if pen_pressed[0] and not hovering:
            if self.last_pos is None:
               pg.draw.circle(self.canvas, self.pen_color, 
                                                pen_pos,
                                                int(self.pen_size)) 
               self.to_next = self.spacing
            else:
                start = pg.Vector2(self.last_pos)
                end = pg.Vector2(pen_pos)
                direction = end - start
                distance = direction.length()

                if distance > 0:
                    direction = direction.normalize()

                    while distance >= self.to_next:
                        start += direction * self.to_next
                        pg.draw.circle(self.canvas, self.pen_color, 
                                       (int(start.x), int(start.y)),
                                       int(self.pen_size))

                        distance -= self.to_next
                        self.to_next = self.spacing

            
                self.to_next -= distance

            self.last_pos = pen_pos

        else:
            self.last_pos = None
            self.to_next = self.spacing
            
    def loop(self):
        while self.running:
            time_delta = self.clock.tick(60) / 1000

            self.events()
            self.draw()

            self.screen1.fill((30, 30, 30))
            self.screen1.blit(self.canvas, (0,0))

            self.manager.update(time_delta)
            self.manager.draw_ui(self.screen1)

            pg.display.flip()
        pg.quit()
    
start_app = App()
start_app.loop()