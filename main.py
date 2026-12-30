FIREBASE_API_KEY = "AIzaSyCY1fJtIIoAqL8Klmwqg_S9Cqhye6OQLTo"
DATABASE_URL = "https://global-shop-f413e-default-rtdb.europe-west1.firebasedatabase.app"
MEU_MPESA = "84 XXX XXXX"
MEU_EMOLA = "86 XXX XXXX"

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
import json, urllib.request, random, string

Window.clearcolor = (0.07, 0.07, 0.15, 1)
carrinho = []
usuario = {"nome": "Visitante", "email": "", "token": ""}

def post(url, dados):
    req = urllib.request.Request(url, data=json.dumps(dados).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read())

def botao(texto, cor=(0.95,0.45,0.1,1), altura=60):
    return Button(text=texto, size_hint_y=None, height=altura, font_size=18, bold=True, background_normal="", background_color=cor)

def titulo(texto):
    return Label(text=texto, font_size=30, bold=True, color=(1,0.6,0.1,1), size_hint_y=None, height=70)

def campo(hint, senha=False):
    return TextInput(hint_text=hint, password=senha, multiline=False, size_hint_y=None, height=55, font_size=17, padding=[15,12])

def menu(tela):
    box = BoxLayout(size_hint_y=None, height=58, spacing=5)
    for nome, destino in [("Inicio","inicio"),("Loja","loja"),("Gift","gift"),("Carrinho","carrinho"),("Perfil","perfil")]:
        b = Button(text=nome, font_size=14, background_normal="", background_color=(0.15,0.15,0.35,1))
        b.bind(on_press=lambda x, d=destino: setattr(tela.manager, "current", d))
        box.add_widget(b)
    return box

class Login(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=25, spacing=12)
        lay.add_widget(titulo("GLOBAL SHOP"))
        lay.add_widget(Label(text="Loja + Gift Cards Online", font_size=19))
        self.email = campo("Email")
        self.senha = campo("Senha", True)
        self.msg = Label(text="", color=(1,0.4,0.4,1))
        lay.add_widget(self.email); lay.add_widget(self.senha); lay.add_widget(self.msg)
        b = botao("ENTRAR ONLINE"); b.bind(on_press=self.entrar); lay.add_widget(b)
        b2 = botao("CRIAR CONTA", (0.1,0.5,0.9,1)); b2.bind(on_press=lambda x: setattr(self.manager,"current","registar")); lay.add_widget(b2)
        self.add_widget(lay)
    def entrar(self, x):
        try:
            r = post(f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={FIREBASE_API_KEY}",
                     {"email": self.email.text.strip(), "password": self.senha.text, "returnSecureToken": True})
            usuario["email"] = self.email.text.strip()
            usuario["nome"] = self.email.text.split("@")[0]
            usuario["token"] = r["idToken"]
            self.manager.current = "inicio"
        except Exception:
            self.msg.text = "Email/senha errados ou sem internet"

class Registar(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=25, spacing=12)
        lay.add_widget(titulo("CRIAR CONTA"))
        self.nome = campo("O teu nome")
        self.email = campo("Email")
        self.numero = campo("Numero M-Pesa/e-Mola")
        self.senha = campo("Senha (6+ letras)", True)
        self.msg = Label(text="", color=(1,0.4,0.4,1))
        for c in [self.nome, self.email, self.numero, self.senha, self.msg]: lay.add_widget(c)
        b = botao("REGISTAR ONLINE"); b.bind(on_press=self.registar); lay.add_widget(b)
        b2 = botao("Ja tenho conta", (0.3,0.3,0.3,1), 50); b2.bind(on_press=lambda x: setattr(self.manager,"current","login")); lay.add_widget(b2)
        self.add_widget(lay)
    def registar(self, x):
        try:
            r = post(f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={FIREBASE_API_KEY}",
                     {"email": self.email.text.strip(), "password": self.senha.text, "returnSecureToken": True})
            usuario.update({"nome": self.nome.text, "email": self.email.text.strip(), "token": r["idToken"]})
            post(f"{DATABASE_URL}/utilizadores.json", {"nome": self.nome.text, "email": self.email.text, "numero": self.numero.text})
            self.manager.current = "inicio"
        except Exception:
            self.msg.text = "Erro: email ja existe ou senha curta"

class Inicio(Screen):
    def __init__(self, **kw):
        super().__init__(**kw); self.lay = BoxLayout(orientation="vertical", padding=20, spacing=12); self.add_widget(self.lay)
    def on_enter(self):
        self.lay.clear_widgets(); self.lay.add_widget(titulo("GLOBAL SHOP"))
        self.lay.add_widget(Label(text=f"Ola, {usuario['nome']}\nPromocoes ate -50%", font_size=20))
        for texto, destino, cor in [("ONLINE STORE","loja",(0.95,0.45,0.1,1)),("GIFT CARD PERSONALIZADO","gift",(0.7,0.2,0.9,1)),("CARRINHO","carrinho",(0.1,0.7,0.4,1)),("MEU PERFIL","perfil",(0.1,0.5,0.9,1))]:
            b = botao(texto, cor, 70); b.bind(on_press=lambda x, d=destino: setattr(self.manager,"current",d)); self.lay.add_widget(b)
        self.lay.add_widget(menu(self))

class Loja(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=15, spacing=10)
        lay.add_widget(titulo("ONLINE STORE"))
        self.busca = campo("Procurar produto...")
        lay.add_widget(self.busca)
        scroll = ScrollView(); self.lista = BoxLayout(orientation="vertical", spacing=10, size_hint_y=None)
        self.lista.bind(minimum_height=self.lista.setter("height")); scroll.add_widget(self.lista)
        lay.add_widget(scroll); lay.add_widget(menu(self)); self.add_widget(lay)
        self.produtos = [("Tenis Nike",2500),("Camiseta",800),("Relogio",1500),("Mochila",1200),("Fone Bluetooth",900),("Telefone",8500),("Laptop",25000),("Oculos de Sol",600)]
        self.busca.bind(text=lambda *a: self.mostrar())
        self.mostrar()
    def mostrar(self):
        self.lista.clear_widgets()
        for nome, preco in self.produtos:
            if self.busca.text.lower() not in nome.lower(): continue
            linha = BoxLayout(size_hint_y=None, height=75, spacing=10)
            linha.add_widget(Label(text=f"{nome}\n{preco} MT", font_size=18))
            b = botao("Comprar", altura=55); b.size_hint_x = 0.4
            b.bind(on_press=lambda x, n=nome, p=preco: carrinho.append((n,p)))
            linha.add_widget(b); self.lista.add_widget(linha)

class Gift(Screen):
    def __init__(self, **kw):
        super().__init__(**kw); self.valor = 1000; self.ocasiao = "Aniversario"
        lay = BoxLayout(orientation="vertical", padding=15, spacing=8)
        lay.add_widget(titulo("GIFT CARD"))
        self.cartao = Button(text="", font_size=21, bold=True, size_hint_y=None, height=165, background_normal="", background_color=(0.7,0.2,0.9,1))
        lay.add_widget(self.cartao)
        valores = BoxLayout(size_hint_y=None, height=50, spacing=8)
        for v in [500,1000,2000,5000,10000]:
            b = botao(str(v), (0.15,0.15,0.35,1), 50); b.font_size = 15
            b.bind(on_press=lambda x, valor=v: self.set_valor(valor)); valores.add_widget(b)
        lay.add_widget(valores)
        cores = BoxLayout(size_hint_y=None, height=50, spacing=8)
        for nome, cor in [("Roxo",(0.7,0.2,0.9,1)),("Laranja",(0.95,0.45,0.1,1)),("Azul",(0.1,0.5,0.9,1)),("Verde",(0.1,0.7,0.4,1)),("Rosa",(0.95,0.3,0.6,1))]:
            b = botao(nome, cor, 50); b.font_size = 13
            b.bind(on_press=lambda x, c=cor: setattr(self.cartao, "background_color", c)); cores.add_widget(b)
        lay.add_widget(cores)
        ocasioes = BoxLayout(size_hint_y=None, height=50, spacing=8)
        for o in ["Aniversario","Natal","Namorados","Formatura"]:
            b = botao(o, (0.25,0.25,0.25,1), 50); b.font_size = 12
            b.bind(on_press=lambda x, oc=o: self.set_ocasiao(oc)); ocasioes.add_widget(b)
        lay.add_widget(ocasioes)
        self.para = campo("Para quem?"); self.de = campo("De quem?")
        self.numero = campo("Numero de quem recebe")
        self.mensagem = campo("Mensagem especial")
        for c in [self.para, self.de, self.numero, self.mensagem]:
            c.bind(text=lambda *a: self.atualizar()); lay.add_widget(c)
        b = botao("ADICIONAR AO CARRINHO", (0.1,0.7,0.4,1)); b.bind(on_press=self.comprar); lay.add_widget(b)
        lay.add_widget(menu(self)); self.add_widget(lay); self.atualizar()
    def set_valor(self, v): self.valor = v; self.atualizar()
    def set_ocasiao(self, o): self.ocasiao = o; self.atualizar()
    def atualizar(self):
        self.cartao.text = f"GLOBAL SHOP - {self.ocasiao}\n{self.valor} MT\nPara: {self.para.text or '---'}\nDe: {self.de.text or '---'}\n{self.mensagem.text or 'Com carinho!'}"
    def comprar(self, x):
        codigo = "GS-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=8))
        carrinho.append((f"Gift {self.valor}MT p/ {self.para.text} [{codigo}]", self.valor))
        self.manager.current = "carrinho"

class Carrinho(Screen):
    def __init__(self, **kw):
        super().__init__(**kw); self.lay = BoxLayout(orientation="vertical", padding=20, spacing=10); self.add_widget(self.lay)
    def on_enter(self):
        self.lay.clear_widgets(); self.lay.add_widget(titulo("CARRINHO"))
        if not carrinho:
            self.lay.add_widget(Label(text="Carrinho vazio", font_size=20))
        else:
            for nome, preco in carrinho: self.lay.add_widget(Label(text=f"{nome} - {preco} MT", font_size=16))
            total = sum(p for n,p in carrinho)
            self.lay.add_widget(Label(text=f"TOTAL: {total} MT", font_size=26, bold=True, color=(1,0.6,0.1,1)))
            b = botao("IR PAGAR", (0.1,0.7,0.4,1)); b.bind(on_press=lambda x: setattr(self.manager,"current","pagamento")); self.lay.add_widget(b)
            b2 = botao("Limpar carrinho", (0.9,0.2,0.2,1), 50); b2.bind(on_press=self.limpar); self.lay.add_widget(b2)
        self.lay.add_widget(menu(self))
    def limpar(self, x): carrinho.clear(); self.on_enter()

class Pagamento(Screen):
    def __init__(self, **kw):
        super().__init__(**kw); self.metodo = "M-Pesa"
        self.lay = BoxLayout(orientation="vertical", padding=20, spacing=12); self.add_widget(self.lay)
    def on_enter(self):
        self.lay.clear_widgets(); self.lay.add_widget(titulo("PAGAMENTO"))
        total = sum(p for n,p in carrinho)
        self.lay.add_widget(Label(text=f"Total: {total} MT\n\nPaga para:\nM-Pesa: {MEU_MPESA}\ne-Mola: {MEU_EMOLA}\n\nDepois confirma abaixo:", font_size=19))
        metodos = BoxLayout(size_hint_y=None, height=55, spacing=8)
        for m in ["M-Pesa", "e-Mola", "Cartao"]:
            b = botao(m, (0.15,0.15,0.35,1), 55)
            b.bind(on_press=lambda x, metodo=m: setattr(self, "metodo", metodo)); metodos.add_widget(b)
        self.lay.add_widget(metodos)
        self.numero = campo("Teu numero que pagou")
        self.codigo = campo("Codigo da transacao")
        self.msg = Label(text="", color=(0.3,1,0.3,1))
        self.lay.add_widget(self.numero); self.lay.add_widget(self.codigo); self.lay.add_widget(self.msg)
        b = botao("JA PAGUEI, CONFIRMAR", (0.1,0.7,0.4,1)); b.bind(on_press=self.confirmar); self.lay.add_widget(b)
        self.lay.add_widget(menu(self))
    def confirmar(self, x):
        if not self.numero.text or not self.codigo.text:
            self.msg.text = "Preenche numero e codigo"; return
        try:
            post(f"{DATABASE_URL}/pedidos.json", {
                "cliente": usuario["nome"], "email": usuario["email"],
                "itens": [f"{n} - {p}MT" for n,p in carrinho],
                "total": sum(p for n,p in carrinho), "metodo": self.metodo,
                "numero_pagamento": self.numero.text, "codigo": self.codigo.text, "estado": "Aguardando confirmacao"})
            carrinho.clear()
            self.msg.text = "Pedido enviado! Vamos confirmar."
        except Exception:
            self.msg.text = "Sem internet, tenta outra vez"

class Perfil(Screen):
    def __init__(self, **kw):
        super().__init__(**kw); self.lay = BoxLayout(orientation="vertical", padding=20, spacing=12); self.add_widget(self.lay)
    def on_enter(self):
        self.lay.clear_widgets(); self.lay.add_widget(titulo("PERFIL"))
        self.lay.add_widget(Label(text=f"Nome: {usuario['nome']}\nEmail: {usuario['email']}\nGlobal Shop - Matola", font_size=19))
        b = botao("SAIR DA CONTA", (0.9,0.2,0.2,1)); b.bind(on_press=lambda x: setattr(self.manager,"current","login")); self.lay.add_widget(b)
        self.lay.add_widget(menu(self))

class GlobalShopApp(App):
    def build(self):
        sm = ScreenManager()
        for tela, nome in [(Login,"login"),(Registar,"registar"),(Inicio,"inicio"),(Loja,"loja"),(Gift,"gift"),(Carrinho,"carrinho"),(Pagamento,"pagamento"),(Perfil,"perfil")]:
            sm.add_widget(tela(name=nome))
        return sm

if __name__ == "__main__":
    GlobalShopApp().run()
