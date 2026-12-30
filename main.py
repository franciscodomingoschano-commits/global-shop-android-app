from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
import urllib.request, urllib.error, json

Window.clearcolor = (1, 0.55, 0, 1)

FIREBASE_API_KEY = "AIzaSyAax9P5fZ6mTQ9xK8vL2nR4wY7bC1dE3fG"
# ATENCAO: troca a chave acima pela tua chave verdadeira que esta no teu main.py antigo

def post(url, dados):
    req = urllib.request.Request(url, data=json.dumps(dados).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read())

class GlobalShop(App):
    def build(self):
        self.root = BoxLayout(orientation="vertical", padding=30, spacing=15)
        self.tela_login()
        return self.root

    def limpar(self):
        self.root.clear_widgets()

    def tela_login(self):
        self.limpar()
        self.root.add_widget(Label(text="GLOBAL SHOP", font_size=38, bold=True, color=(1,1,1,1)))
        self.root.add_widget(Label(text="ENTRAR ONLINE", font_size=20, color=(1,1,1,1)))
        self.email = TextInput(hint_text="Email", multiline=False, size_hint_y=None, height=55)
        self.senha = TextInput(hint_text="Senha", password=True, multiline=False, size_hint_y=None, height=55)
        self.msg = Label(text="", color=(1,1,1,1))
        btn = Button(text="ENTRAR ONLINE", size_hint_y=None, height=60, background_color=(0.1,0.1,0.1,1))
        btn.bind(on_press=self.entrar)
        btn2 = Button(text="CRIAR CONTA", size_hint_y=None, height=55)
        btn2.bind(on_press=self.tela_registo)
        self.root.add_widget(self.email)
        self.root.add_widget(self.senha)
        self.root.add_widget(btn)
        self.root.add_widget(btn2)
        self.root.add_widget(self.msg)

    def tela_registo(self, *a):
        self.limpar()
        self.root.add_widget(Label(text="CRIAR CONTA", font_size=32, bold=True, color=(1,1,1,1)))
        self.email = TextInput(hint_text="Email", multiline=False, size_hint_y=None, height=55)
        self.senha = TextInput(hint_text="Senha (minimo 6)", password=True, multiline=False, size_hint_y=None, height=55)
        self.msg = Label(text="", color=(1,1,1,1))
        btn = Button(text="REGISTAR", size_hint_y=None, height=60, background_color=(0.1,0.1,0.1,1))
        btn.bind(on_press=self.registar)
        btn2 = Button(text="Ja tenho conta", size_hint_y=None, height=55)
        btn2.bind(on_press=lambda x: self.tela_login())
        self.root.add_widget(self.email)
        self.root.add_widget(self.senha)
        self.root.add_widget(btn)
        self.root.add_widget(btn2)
        self.root.add_widget(self.msg)

    def entrar(self, *a):
        email = self.email.text.strip().lower()
        senha = self.senha.text.strip()
        self.msg.text = "A entrar..."
        url = "https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=" + FIREBASE_API_KEY
        res = post(url, {"email": email, "password": senha, "returnSecureToken": True})
        if "idToken" in res:
            self.tela_loja(email)
        else:
            erro = res.get("error", {}).get("message", "Erro desconhecido")
            self.msg.text = "Erro: " + erro

    def registar(self, *a):
        email = self.email.text.strip().lower()
        senha = self.senha.text.strip()
        if len(senha) < 6:
            self.msg.text = "Senha curta, minimo 6"
            return
        self.msg.text = "A registar..."
        url = "https://identitytoolkit.googleapis.com/v1/accounts:signUp?key=" + FIREBASE_API_KEY
        res = post(url, {"email": email, "password": senha, "returnSecureToken": True})
        if "idToken" in res:
            self.tela_loja(email)
        else:
            erro = res.get("error", {}).get("message", "Erro desconhecido")
            self.msg.text = "Erro: " + erro

    def tela_loja(self, email):
        self.limpar()
        Window.clearcolor = (1, 1, 1, 1)
        self.root.add_widget(Label(text="GLOBAL SHOP", font_size=32, bold=True, color=(1,0.55,0,1), size_hint_y=None, height=50))
        self.root.add_widget(Label(text="Bem-vindo " + email, color=(0,0,0,1), size_hint_y=None, height=30))
        scroll = ScrollView()
        lista = BoxLayout(orientation="vertical", spacing=10, size_hint_y=None)
        lista.bind(minimum_height=lista.setter("height"))
        produtos = ["Tenis Nike - 2500 MT", "Camiseta - 800 MT", "Relogio - 1500 MT", "
