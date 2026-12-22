from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.graphics import Ellipse, Color
from kivy.clock import Clock
from kivy.core.window import Window
import random

class Game(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.score = 0
        self.star_x = random.randint(50, 350)
        self.star_y = 600
        self.label = Label(text="Score: 0", pos=(20, 700), size=(200, 50), font_size=30)
        self.add_widget(self.label)
        Clock.schedule_interval(self.update, 1/60)

    def update(self, dt):
        self.star_y -= 4
        if self.star_y < 0:
            self.star_y = Window.height
            self.star_x = random.randint(30, int(Window.width - 60))
        self.canvas.clear()
        with self.canvas:
            Color(1, 0.85, 0)
            Ellipse(pos=(self.star_x, self.star_y), size=(50, 50))
        self.label.text = f"Score: {self.score}"

    def on_touch_down(self, touch):
        if self.star_x < touch.x < self.star_x + 50 and self.star_y < touch.y < self.star_y + 50:
            self.score += 1
            self.star_y = Window.height
            self.star_x = random.randint(30, int(Window.width - 60))

class CatchStarApp(App):
    def build(self):
        return Game()

if __name__ == "__main__":
    CatchStarApp().run()
