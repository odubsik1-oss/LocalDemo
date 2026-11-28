
import random
from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp, sp
from kivy.core.window import Window
from kivy.animation import Animation
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle

Window.clearcolor = (0.025, 0.025, 0.03, 1)

PASSWORD = "952014"

class Panel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = dp(15)
        self.spacing = dp(10)
        with self.canvas.before:
            Color(0.075, 0.075, 0.085, 1)
            self.bg = RoundedRectangle(
                pos=self.pos, size=self.size, radius=[dp(12)]
            )
        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

class AttackDemo(App):
    def build(self):
        self.seconds = 90 * 60
        self.unlocked = False

        root = BoxLayout(
            orientation="vertical",
            padding=dp(18),
            spacing=dp(12)
        )

        root.add_widget(Label(
            text="[b]⚠ SECURITY ALERT ⚠[/b]",
            markup=True,
            font_size=sp(25),
            color=(1, 0.12, 0.12, 1),
            size_hint_y=None,
            height=dp(65)
        ))

        self.warning = Label(
            text="[b]LOCAL SECURITY DEMONSTRATION[/b]",
            markup=True,
            font_size=sp(12),
            color=(0.8, 0.8, 0.8, 1),
            size_hint_y=None,
            height=dp(30)
        )
        root.add_widget(self.warning)

        info = Panel(size_hint_y=None, height=dp(115))
        info.add_widget(Label(
            text=f"DEVICE ID: DEVICE-{random.randint(100000, 999999)}",
            color=(1, 1, 1, 1),
            font_size=sp(15)
        ))
        info.add_widget(Label(
            text=f"SESSION: {random.randint(10000000, 99999999)}",
            color=(0.7, 0.7, 0.7, 1),
            font_size=sp(13)
        ))
        root.add_widget(info)

        root.add_widget(Label(
            text="[b]TIME REMAINING[/b]",
            markup=True,
            color=(0.8, 0.8, 0.8, 1),
            size_hint_y=None,
            height=dp(35)
        ))

        self.timer = Label(
            text="90:00",
            font_size=sp(55),
            bold=True,
            color=(1, 0.12, 0.12, 1),
            size_hint_y=None,
            height=dp(85)
        )
        root.add_widget(self.timer)

        self.warning_text = Label(
            text="[b]PAY WITHIN 90 MINUTES OR ELSE YOUR FILES WILL BECOME INACCESSIBLE[/b]",
            markup=True,
            font_size=sp(14),
            color=(1, 0.18, 0.18, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=dp(85)
        )
        self.warning_text.bind(
            size=lambda obj, val: setattr(obj, "text_size", val)
        )
        root.add_widget(self.warning_text)

        payment = Panel(size_hint_y=None, height=dp(100))
        payment.add_widget(Label(
            text="[b]PAYMENT PANEL[/b]",
            markup=True,
            color=(1, 1, 1, 1),
            font_size=sp(17)
        ))
        payment.add_widget(Label(
            text="DEMO PAYMENT — NO REAL PAYMENT",
            color=(1, 0.2, 0.2, 1),
            font_size=sp(12)
        ))
        root.add_widget(payment)

        self.password = TextInput(
            hint_text="Enter demo password",
            password=True,
            multiline=False,
            size_hint_y=None,
            height=dp(52),
            font_size=sp(17),
            halign="center",
            background_color=(0.12, 0.12, 0.14, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 0.2, 0.2, 1)
        )
        root.add_widget(self.password)

        button = Button(
            text="UNLOCK DEMO",
            size_hint_y=None,
            height=dp(55),
            background_normal="",
            background_color=(0.65, 0.02, 0.02, 1),
            color=(1, 1, 1, 1),
            font_size=sp(18),
            bold=True
        )
        button.bind(on_release=self.unlock)
        root.add_widget(button)

        self.status = Label(
            text="LOCAL DEMO ACTIVE • FILES UNTOUCHED",
            color=(0.6, 0.6, 0.6, 1),
            font_size=sp(10),
            size_hint_y=None,
            height=dp(30)
        )
        root.add_widget(self.status)

        Clock.schedule_interval(self.tick, 1)
        Clock.schedule_interval(self.flash, 0.8)

        return root

    def tick(self, dt):
        if self.unlocked:
            return

        if self.seconds > 0:
            self.seconds -= 1
            minutes, seconds = divmod(self.seconds, 60)
            self.timer.text = f"{minutes:02}:{seconds:02}"
        else:
            self.timer.text = "00:00"

    def flash(self, dt):
        if self.unlocked:
            return

        anim = Animation(opacity=0.35, duration=0.35) + Animation(
            opacity=1, duration=0.35
        )
        anim.start(self.warning)

    def unlock(self, instance):
        if self.password.text == PASSWORD:
            self.unlocked = True
            self.timer.text = "UNLOCKED"
            self.timer.color = (0, 1, 0.4, 1)
            self.status.text = "DEMO COMPLETED"
            self.status.color = (0, 1, 0.4, 1)
            self.warning.text = "[b]ACCESS GRANTED[/b]"
            self.password.disabled = True
            instance.disabled = True
        else:
            self.status.text = "INCORRECT PASSWORD"
            self.status.color = (1, 0.1, 0.1, 1)

AttackDemo().run()
      
