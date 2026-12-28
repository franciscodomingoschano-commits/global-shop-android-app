
__version__ = "1.0.0"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window

Window.clearcolor = (0.94, 0.94, 0.94, 1)

GOLD = (0.76, 0.60, 0.28, 1)
BLACK = (0.08, 0.08, 0.08, 1)

class Home(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        layout.add_widget(Label(
            text="[b]GLOBAL SHOP[/b]",
            markup=True,
            color=BLACK,
            font_size=35
        ))

        layout.add_widget(Label(
            text="Your World. Your Shopping.",
            color=BLACK,
            font_size=18
        ))

        loja = Button(
            text="ONLINE STORE",
            background_normal="",
            background_color=BLACK,
            color=(1, 1, 1, 1)
        )
        loja.bind(on_press=lambda x:
                  setattr(self.manager, "current", "store"))

        gift = Button(
            text="GIFT CARDS",
            background_normal="",
            background_color=GOLD,
            color=(1, 1, 1, 1)
        )
        gift.bind(on_press=lambda x:
                  setattr(self.manager, "current", "gift"))

        layout.add_widget(loja)
        layout.add_widget(gift)

        self.add_widget(layout)


class Store(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=25)

        layout.add_widget(Label(
            text="GLOBAL SHOP - ONLINE STORE",
            color=BLACK,
            font_size=23
        ))

        layout.add_widget(Label(
            text="Produtos e encomendas em breve!",
            color=BLACK
        ))

        btn = Button(text="VOLTAR")
        btn.bind(on_press=lambda x:
                 setattr(self.manager, "current", "home"))
        layout.add_widget(btn)
        self.add_widget(layout)


class Gift(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=25)

        layout.add_widget(Label(
            text="GLOBAL SHOP GIFT CARDS",
            color=BLACK,
            font_size=23
        ))

        for valor in ["$5", "$10", "$20", "$50", "$100"]:
            layout.add_widget(Label(
                text="Gift Card " + valor,
                color=GOLD,
                font_size=22
            ))

        btn = Button(text="VOLTAR")
        btn.bind(on_press=lambda x:
                 setattr(self.manager, "current", "home"))
        layout.add_widget(btn)
        self.add_widget(layout)


class GlobalShop(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Home(name="home"))
        sm.add_widget(Store(name="store"))
        sm.add_widget(Gift(name="gift"))
        return sm


if __name__ == "__main__":
    GlobalShop().run()

__version__ = "1.0.0"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window

Window.clearcolor = (0.94, 0.94, 0.94, 1)

GOLD = (0.76, 0.60, 0.28, 1)
BLACK = (0.08, 0.08, 0.08, 1)

class Home(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        layout.add_widget(Label(
            text="[b]GLOBAL SHOP[/b]",
            markup=True,
            color=BLACK,
            font_size=35
        ))

        layout.add_widget(Label(
            text="Your World. Your Shopping.",
            color=BLACK,
            font_size=18
        ))

        loja = Button(
            text="ONLINE STORE",
            background_normal="",
            background_color=BLACK,
            color=(1, 1, 1, 1)
        )
        loja.bind(on_press=lambda x:
                  setattr(self.manager, "current", "store"))

        gift = Button(
            text="GIFT CARDS",
            background_normal="",
            background_color=GOLD,
            color=(1, 1, 1, 1)
        )
        gift.bind(on_press=lambda x:
                  setattr(self.manager, "current", "gift"))

        layout.add_widget(loja)
        layout.add_widget(gift)

        self.add_widget(layout)


class Store(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=25)

        layout.add_widget(Label(
            text="GLOBAL SHOP - ONLINE STORE",
            color=BLACK,
            font_size=23
        ))

        layout.add_widget(Label(
            text="Produtos e encomendas em breve!",
            color=BLACK
        ))

        btn = Button(text="VOLTAR")
        btn.bind(on_press=lambda x:
                 setattr(self.manager, "current", "home"))
        layout.add_widget(btn)
        self.add_widget(layout)


class Gift(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=25)

        layout.add_widget(Label(
            text="GLOBAL SHOP GIFT CARDS",
            color=BLACK,
            font_size=23
        ))

        for valor in ["$5", "$10", "$20", "$50", "$100"]:
            layout.add_widget(Label(
                text="Gift Card " + valor,
                color=GOLD,
                font_size=22
            ))

        btn = Button(text="VOLTAR")
        btn.bind(on_press=lambda x:
                 setattr(self.manager, "current", "home"))
        layout.add_widget(btn)
        self.add_widget(layout)


class GlobalShop(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Home(name="home"))
        sm.add_widget(Store(name="store"))
        sm.add_widget(Gift(name="gift"))
        return sm


if __name__ == "__main__":
    GlobalShop().run()

