class Gift(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.valor = 1000
        self.cor = (0.7, 0.2, 0.9, 1)

        lay = BoxLayout(orientation="vertical", padding=15, spacing=10)
        lay.add_widget(titulo("🎁 GIFT CARD"))

        # PRE-VISUALIZACAO DO CARTAO
        self.cartao = Button(
            text="GLOBAL SHOP\n🎁 1000 MT\nPara: ---\nDe: ---\nFeliz Aniversario!",
            font_size=22, bold=True, size_hint_y=None, height=180,
            background_normal="", background_color=self.cor
        )
        lay.add_widget(self.cartao)

        # VALORES
        valores = BoxLayout(size_hint_y=None, height=55, spacing=8)
        for v in [500, 1000, 2000, 5000]:
            b = botao(f"{v}", (0.15,0.15,0.35,1), 55)
            b.bind(on_press=lambda x, valor=v: self.mudar_valor(valor))
            valores.add_widget(b)
        lay.add_widget(valores)

        # CORES / DESIGN
        cores = BoxLayout(size_hint_y=None, height=55, spacing=8)
        for nome, cor in [("Roxo",(0.7,0.2,0.9,1)), ("Laranja",(0.95,0.45,0.1,1)), ("Azul",(0.1,0.5,0.9,1)), ("Verde",(0.1,0.7,0.4,1)), ("Vermelho",(0.9,0.2,0.2,1))]:
            b = botao(nome, cor, 55)
            b.font_size = 14
            b.bind(on_press=lambda x, c=cor: self.mudar_cor(c))
            cores.add_widget(b)
        lay.add_widget(cores)

        # PERSONALIZAR
        self.para = campo("Para quem? Ex: Maria")
        self.de = campo("De quem? O teu nome")
        self.mensagem = campo("Mensagem: Feliz Aniversario!")
        for c in [self.para, self.de, self.mensagem]:
            c.bind(text=lambda *a: self.atualizar())
            lay.add_widget(c)

        b = botao("ADICIONAR AO CARRINHO", (0.1,0.7,0.4,1))
        b.bind(on_press=self.comprar)
        lay.add_widget(b)

        lay.add_widget(menu(self))
        self.add_widget(lay)

    def mudar_valor(self, valor):
        self.valor = valor
        self.atualizar()

    def mudar_cor(self, cor):
        self.cor = cor
        self.cartao.background_color = cor

    def atualizar(self):
        para = self.para.text or "---"
        de = self.de.text or "---"
        msg = self.mensagem.text or "Feliz Aniversario!"
        self.cartao.text = f"GLOBAL SHOP\n🎁 {self.valor} MT\nPara: {para}\nDe: {de}\n{msg}"

    def comprar(self, x):
        para = self.para.text or "Alguem"
        carrinho.append((f"🎁 Gift Card {self.valor} MT para {para}", self.valor))
        self.manager.current = "carrinho"
