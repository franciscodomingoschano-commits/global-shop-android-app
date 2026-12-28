from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
import json, os

Window.clearcolor = (0.07, 0.07, 0.15, 1)
carrinho = []
usuario = {"nome": "Visitante"}
ARQUIVO = "conta.json"

def salvar(nome, numero, senha):
    with open(ARQUIVO, "w") as f:
        json.dump({"nome": nome, "numero": numero, "senha": senha}, f)

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO) as f:
            return json.load(f)
    return None

def botao(texto, cor=(0.95, 0.45, 0.1, 1), altura=65):
    return Button(text=texto, size_hint_y=None, height=altura, font_size=19, bold=True, background_normal="", background_color=cor)

def titulo(texto):
    return Label(text=texto, font_size=34, bold=True, color=(1,0.6,0.1,1), size_hint_y=None, height=80)

def campo(hint, senha=False):
    return TextInput(hint_text=hint, password=senha, multiline=False, size_hint_y=None, height=60, font_size=18, padding=[15,15])

def menu(tela):
    box = BoxLayout(size_hint_y=None, height=60, spacing=5)
    for nome, destino in [("Inicio","inicio"),("Loja","loja"),("Gift","gift"),("Carrinho","carrinho"),("Perfil","perfil")]:
        b = Button(text=nome, font_size=14, background_normal="", background_color=(0.15,0.15,0.35,1))
        b.bind(on_press=lambda x, d=destino: setattr(tela.manager, "current", d))
        box.add_widget(b)
    return box

class Login(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=25, spacing=15)
        lay.add_widget(titulo("GLOBAL SHOP"))
        lay.add_widget(Label(text="🛍️ A tua loja online", font_size=20))
        self.numero = campo("Numero de telefone")
        self.senha = campo("Senha", True)
        self.msg = Label(text="", color=(1,0.3,0.3,1))
        lay.add_widget(self.numero); lay.add_widget(self.senha); lay.add_widget(self.msg)
        b = botao("ENTRAR"); b.bind(on_press=self.entrar); lay.add_widget(b)
        b2 = botao("CRIAR CONTA", (0.1,0.5,0.9,1)); b2.bind(on_press=lambda x: setattr(self.manager,"current","registar")); lay.add_widget(b2)
        b3 = botao("Entrar como visitante", (0.3,0.3,0.3,1), 50); b3.bind(on_press=lambda x: setattr(self.manager,"current","inicio")); lay.add_widget(b3)
        self.add_widget(lay)
    def entrar(self, x):
        conta = carregar()
        if conta and self.numero.text == conta["numero"] and self.senha.text == conta["senha"]:
            usuario["nome"] = conta["nome"]
            self.manager.current = "inicio"
        else:
            self.msg.text = "Numero ou senha errados. Cria conta primeiro."

class Registar(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=25, spacing=15)
        lay.add_widget(titulo("CRIAR CONTA"))
        self.nome = campo("O teu nome")
        self.numero = campo("Numero de telefone")
        self.senha = campo("Cria uma senha", True)
        self.msg = Label(text="", color=(1,0.3,0.3,1))
        lay.add_widget(self.nome); lay.add_widget(self.numero); lay.add_widget(self.senha); lay.add_widget(self.msg)
        b = botao("REGISTAR"); b.bind(on_press=self.registar); lay.add_widget(b)
        b2 = botao("Ja tenho conta", (0.3,0.3,0.3,1), 50); b2.bind(on_press=lambda x: setattr(self.manager,"current","login")); lay.add_widget(b2)
        self.add_widget(lay)
    def registar(self, x):
        if not self.nome.text or not self.numero.text or not self.senha.text:
            self.msg.text = "Preenche tudo"
            return
        salvar(self.nome.text, self.numero.text, self.senha.text)
        usuario["nome"] = self.nome.text
        self.manager.current = "inicio"

class Inicio(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.lay = BoxLayout(orientation="vertical", padding=20, spacing=15)
        self.add_widget(self.lay)
    def on_enter(self):
        self.lay.clear_widgets()
        self.lay.add_widget(titulo("GLOBAL SHOP"))
        self.lay.add_widget(Label(text=f"Ola, {usuario['nome']} 👋\n🔥 Promocoes de hoje ate -50%", font_size=20))
        for texto, destino, cor in [("🛒 ONLINE STORE","loja",(0.95,0.45,0.1,1)),("🎁 GIFT CARDS","gift",(0.7,0.2,0.9,1)),("🧺 MEU CARRINHO","carrinho",(0.1,0.7,0.4,1))]:
            b = botao(texto, cor, 75)
            b.bind(on_press=lambda x, d=destino: setattr(self.manager,"current",d))
            self.lay.add_widget(b)
        self.lay.add_widget(menu(self))

class Loja(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=15, spacing=10)
        lay.add_widget(titulo("ONLINE STORE"))
        scroll = ScrollView()
        lista = BoxLayout(orientation="vertical", spacing=10, size_hint_y=None)
        lista.bind(minimum_height=lista.setter("height"))
        produtos = [("👟 Tenis Nike",2500),("👕 Camiseta",800),("⌚ Relogio",1500),("🎒 Mochila",1200),("🕶️ Oculos de Sol",600),("🎧 Fone Bluetooth",900),("📱 Telefone",8500),("💻 Laptop",25000)]
        for nome, preco in produtos:
            linha = BoxLayout(size_hint_y=None, height=80, spacing=10, padding=10)
            linha.add_widget(Label(text=f"{nome}\n{preco} MT", font_size=19))
            b = botao("Comprar", (0.95,0.45,0.1,1), 60); b.size_hint_x = 0.4
            b.bind(on_press=lambda x, n=nome, p=preco: carrinho.append((n,p)))
            linha.add_widget(b); lista.add_widget(linha)
        scroll.add_widget(lista); lay.add_widget(scroll); lay.add_widget(menu(self))
        self.add_widget(lay)

class Gift(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=20, spacing=15)
        lay.add_widget(titulo("🎁 GIFT CARDS"))
        for valor in [500,1000,2000,5000]:
            b = botao(f"Gift Card {valor} MT", (0.7,0.2,0.9,1), 75)
            b.bind(on_press=lambda x, v=valor: carrinho.append((f"Gift Card {v} MT", v)))
            lay.add_widget(b)
        lay.add_widget(menu(self)); self.add_widget(lay)

class Carrinho(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.lay = BoxLayout(orientation="vertical", padding=20, spacing=12)
        self.add_widget(self.lay)
    def on_enter(self):
        self.lay.clear_widgets(); self.lay.add_widget(titulo("🧺 CARRINHO"))
        if not carrinho:
            self.lay.add_widget(Label(text="Carrinho vazio", font_size=20))
        else:
            total = sum(p for n,p in carrinho)
            for nome, preco in carrinho:
                self.lay.add_widget(Label(text=f"{nome} - {preco} MT", font_size=18))
            self.lay.add_widget(Label(text=f"TOTAL: {total} MT", font_size=26, bold=True, color=(1,0.6,0.1,1)))
            self.lay.add_widget(botao("FINALIZAR COMPRA", (0.1,0.7,0.4,1)))
        self.lay.add_widget(menu(self))

class Perfil(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.lay = BoxLayout(orientation="vertical", padding=20, spacing=15)
        self.add_widget(self.lay)
    def on_enter(self):
        self.lay.clear_widgets(); self.lay.add_widget(titulo("👤 PERFIL"))
        self.lay.add_widget(Label(text=f"Nome: {usuario['nome']}\nGlobal Shop\nMatola, Mocambique", font_size=20))
        b = botao("SAIR DA CONTA", (0.9,0.2,0.2,1))
        b.bind(on_press=lambda x: setattr(self.manager,"current","login"))
        self.lay.add_widget(b); self.lay.add_widget(menu(self))

class GlobalShopApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Login(name="login")); sm.add_widget(Registar(name="registar"))
        sm.add_widget(Inicio(name="inicio")); sm.add_widget(Loja(name="loja"))
        sm.add_widget(Gift(name="gift")); sm.add_widget(Carrinho(name="carrinho"))
        sm.add_widget(Perfil(name="perfil"))
        return sm

if __name__ == "__main__":
    GlobalShopApp().run()
