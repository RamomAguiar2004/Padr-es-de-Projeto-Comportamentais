class FormaPagamento:
    def executar(self, valor):
        pass


class Pix(FormaPagamento):
    def executar(self, valor):
        print("Pagamento de", valor, "realizado com Pix")


class Cartao(FormaPagamento):
    def executar(self, valor):
        print("Pagamento de", valor, "realizado com Cartao")


class Boleto(FormaPagamento):
    def executar(self, valor):
        print("Pagamento de", valor, "realizado com Boleto")


class Pedido:
    def __init__(self, metodo):
        self.metodo = metodo

    def pagar(self, valor):
        self.metodo.executar(valor)


p1 = Pix()
pedido1 = Pedido(p1)
pedido1.pagar(50)

p2 = Cartao()
pedido2 = Pedido(p2)
pedido2.pagar(120)

p3 = Boleto()
pedido3 = Pedido(p3)
pedido3.pagar(200)