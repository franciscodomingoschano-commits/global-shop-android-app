from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

Window.clearcolor = (0.05, 0.05, 0.1, 1)
carrinho = []

def menu(tela):
    box = BoxLayout(size_hint_y=None, height=60, spacing=5, padding=5)
    for nome, destino in [("Inicio","inicio"),("Loja","loja"),("Gift","gift"),("Carrinho","carrinho"),("Perfil","perfil")]:
        b = Button(text=nome, font_size=14)
        b.bind(on_press=lambda x, d=destino: setattr(tela.manager, "current", d))
        box.add_widget(b)
    return box

def titulo(texto):
    return Label(text=texto, font_size=32, bold=True, size_hint_y=None, height=80)

class Inicio(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=20, spacing=15)
        lay.add_widget(titulo("GLOBAL SHOP"))
        lay.add_widget(Label(text="Bem-vindo a tua loja online", font_size=18))
        for texto, destino in [("ONLINE STORE","loja"),("GIFT CARDS","gift"),("MEU CARRINHO","carrinho")]:
            b = Button(text=texto, size_hint_y=None, height=70, font_size=20)
            b.bind(on_press=lambda x, d=destino: setattr(self.manager, "current", d))
            lay.add_widget(b)
        lay.add_widget(menu(self))
        self.add_widget(lay)

class Loja(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=15, spacing=10)
        lay.add_widget(titulo("ONLINE STORE"))
        scroll = ScrollView()
        lista = BoxLayout(orientation="vertical", spacing=10, size_hint_y=None)
        lista.bind(minimum_height=lista.setter("height"))
        produtos = [("Tenis Nike", 2500),("Camiseta", 800),("Relogio", 1500),("Mochila", 1200),("Oculos de Sol", 600),("Fone Bluetooth", 900)]
        for nome, preco in produtos:
            linha = BoxLayout(size_hint_y=None, height=70, spacing=10)
            linha.add_widget(Label(text=f"{nome}\n{preco} MT", font_size=18))
            b = Button(text="Comprar", size_hint_x=0.4)
            b.bind(on_press=lambda x, n=nome, p=preco: carrinho.append((n,p)))
            linha.add_widget(b)
            lista.add_widget(linha)
        scroll.add_widget(lista)
        lay.add_widget(scroll)
        lay.add_widget(menu(self))
        self.add_widget(lay)

class Gift(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=20, spacing=15)
        lay.add_widget(titulo("GIFT CARDS"))
        for valor in [500, 1000, 2000, 5000]:
            b = Button(text=f"Gift Card {valor} MT", size_hint_y=None, height=70, font_size=20)
            b.bind(on_press=lambda x, v=valor: carrinho.append((f"Gift Card {v} MT", v)))
            lay.add_widget(b)
        lay.add_widget(menu(self))
        self.add_widget(lay)

class Carrinho(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.lay = BoxLayout(orientation="vertical", padding=20, spacing=15)
        self.add_widget(self.lay)
    def on_enter(self):
        self.lay.clear_widgets()
        self.lay.add_widget(titulo("CARRINHO"))
        if not carrinho:
            self.lay.add_widget(Label(text="Carrinho vazio", font_size=20))
        else:
            total = 0
            for nome, preco in carrinho:
                total += preco
                self.lay.add_widget(Label(text=f"{nome} - {preco} MT", font_size=18))
            self.lay.add_widget(Label(text=f"TOTAL: {total} MT", font_size=24, bold=True))
        self.lay.add_widget(menu(self))

class Perfil(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=20, spacing=15)
        lay.add_widget(titulo("PERFIL"))
        lay.add_widget(Label(text="Global Shop\nMatola, Mocambique\nWhatsApp: o teu numero aqui", font_size=20))
        lay.add_widget(menu(self))
        self.add_widget(lay)

class GlobalShopApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Inicio(name="inicio"))
        sm.add_widget(Loja(name="loja"))
        sm.add_widget(Gift(name="gift"))
        sm.add_widget(Carrinho(name="carrinho"))
        sm.add_widget(Perfil(name="perfil"))
        return sm

if __name__ == "__main__":
    GlobalShopApp().run()
