import pygame as pg
import pygame_gui as gui

class App:

    def __init__(self):
        pg.init()
        self.screen1 = pg.display.set_mode((1000,800), pg.RESIZABLE)
        self.layers = []
        for layer in range(3):
            canvas = pg.Surface((1000, 800), pg.SRCALPHA)
            canvas.fill((0, 0, 0, 0))
            self.layers.append(canvas)
        self.active_canvas = 0
        self.canvas_visualbility = [True, True, True]

        
        self.clock = pg.time.Clock()

        self.manager = gui.UIManager((1000, 800), "theme.json")
        self.last_pos = None
        self.pen_color = pg.Color(255, 255, 255)
        self.pen_size = 1
        self.spacing = 5
        self.to_next = self.spacing

        self.eraser = False
        self.square = False

        self.running = True

        self.color_button = gui.elements.UIButton(relative_rect=pg.Rect(10, 10, 120, 40),
                                                   text="color", manager=self.manager, object_id="defaults")
        
        self.size_slider = gui.elements.UIHorizontalSlider(relative_rect=pg.Rect(10, 70, 200, 30),
                                                      start_value=self.pen_size,
                                                      value_range=(1, 50), manager=self.manager)
        self.clean_button = gui.elements.UIButton(relative_rect=pg.Rect(150, 10, 120, 40), 
                                                 text='clear', manager=self.manager, object_id="defaults")
        self.spacing_slider = gui.elements.UIHorizontalSlider(relative_rect=pg.Rect(10, 120, 200, 30),
                                                              start_value=self.spacing,
                                                              value_range=(1, 100), manager=self.manager)
        self.spacing_label = gui.elements.UILabel(relative_rect=pg.Rect(10, 100, 200, 25), text= (f'Brush Spacing: {int(self.spacing)}'), manager=self.manager)
        self.size_label = gui.elements.UILabel(relative_rect=pg.Rect(10, 50, 200, 25), text= (f'Brush Size: {int(self.pen_size)}'), manager=self.manager)

        
        self.layer_buttons = []
        for button in range(3):
            button = gui.elements.UIButton(relative_rect=pg.Rect(410 + button * 130, 10, 120, 40),
                                            text=f'layer {button + 1}', manager=self.manager, object_id="defaults")
            self.layer_buttons.append(button)

        self.visibility_buttons = []
        for i in range(3):
            button = gui.elements.UIButton(relative_rect=pg.Rect(410 + i * 130, 50, 120, 40),
                                            text='visible', manager=self.manager, object_id="defaults")
            self.visibility_buttons.append(button)

        self.eraser_button = gui.elements.UIButton(relative_rect=pg.Rect(280, 10, 120, 40),
                                                   text='Eraser: OFF', manager=self.manager, object_id="defaults")
        self.square_button = gui.elements.UIButton(relative_rect=pg.Rect(800, 10, 120, 40),
                                                   text='square: OFF', manager=self.manager, object_id="defaults")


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
                    self.size_label.set_text(f'Brush Size: {int(self.pen_size)}')
                if event.ui_element == self.spacing_slider:
                    self.spacing = event.value
                    self.spacing_label.set_text(f'Brush Spacing: {int(self.spacing)}')

            if event.type == gui.UI_BUTTON_PRESSED:
                if event.ui_element == self.clean_button:
                    self.layers[self.active_canvas].fill((0, 0, 0, 0))

            if event.type == pg.VIDEORESIZE:
                #gotta store because we reseting
                old_canvas = self.layers
                self.screen1 = pg.display.set_mode((event.w, event.h), pg.RESIZABLE)

                self.layers = []
                for old_layer in old_canvas:
                    new_layer = pg.Surface((event.w, event.h), pg.SRCALPHA)
                    new_layer.fill((0, 0, 0, 0))
                    new_layer.blit(old_layer, (0,0))

                    self.layers.append(new_layer)
                    self.last_pos = None
                    self.to_next = self.spacing

            if event.type == gui.UI_BUTTON_PRESSED:
                for i, button in enumerate(self.layer_buttons):
                    if event.ui_element == button:
                        self.active_canvas = i
                        self.last_pos = None
                        self.to_next = self.spacing

                        #print(self.active_canvas)

            if event.type == gui.UI_BUTTON_PRESSED:
                for i, button in enumerate(self.visibility_buttons):
                    if event.ui_element == button:
                        self.canvas_visualbility[i] = not self.canvas_visualbility[i]
                        if self.canvas_visualbility[i]:
                            button.set_text('visible')
                        else:
                            button.set_text('hidden')
            if event.type == gui.UI_BUTTON_PRESSED:
                if event.ui_element == self.eraser_button:
                    self.eraser = not self.eraser
                if self.eraser:
                    self.eraser_button.set_text('Eraser: ON')
                else:
                    self.eraser_button.set_text('Eraser: OFF')

                if event.type == gui.UI_BUTTON_PRESSED:
                    if event.ui_element == self.square_button:
                        self.square = not self.square
                    if self.square:
                        self.square_button.set_text('Square: ON')
                    else:
                        self.square_button.set_text('Square: OFF')


            
    def draw(self):
        pen_pos = pg.mouse.get_pos()
        pen_pressed = pg.mouse.get_pressed()
        hovering = self.manager.get_hovering_any_element()

        if self.eraser:
            draw_color = (0, 0, 0, 0)
        else:
            draw_color = self.pen_color

        if pen_pressed[0] and not hovering and self.square == False:
            if self.last_pos is None:
               pg.draw.circle(self.layers[self.active_canvas], draw_color, 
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
                        pg.draw.circle(self.layers[self.active_canvas], draw_color, 
                                       (int(start.x), int(start.y)),
                                       int(self.pen_size))

                        distance -= self.to_next
                        self.to_next = self.spacing

            
                self.to_next -= distance

            self.last_pos = pen_pos

        elif pen_pressed[0] and not hovering and self.square == True:
                    if self.last_pos is None:
                       pg.draw.rect(self.layers[self.active_canvas], draw_color, 
                                                        pg.Rect(pen_pos[0], pen_pos[1], self.pen_size, self.pen_size))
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
                                pg.draw.rect(self.layers[self.active_canvas], draw_color, 
                                                                pg.Rect((start.x), (start.y), self.pen_size, self.pen_size))
        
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
            for i in range(3):
                if self.canvas_visualbility[i]:
                    self.screen1.blit(self.layers[i])

            self.manager.update(time_delta)
            self.manager.draw_ui(self.screen1)

            pg.display.flip()
        pg.quit()
    
start_app = App()
start_app.loop()
