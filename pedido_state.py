# =====================================================
# Exercício Prático – Padrão de Projeto: State
# Autor: [Seu Nome Completo]
# Data: [Data de Entrega]
# Descrição:
# Implementação de um sistema de pedidos online que muda
# de comportamento conforme o estado do pedido.
# =====================================================

from abc import ABC, abstractmethod

# Interface do estado
class OrderState(ABC):
    @abstractmethod
    def pagar(self, order): pass
    @abstractmethod
    def enviar(self, order): pass
    @abstractmethod
    def entregar(self, order): pass
    @abstractmethod
    def cancelar(self, order): pass


# Estado: Novo
class NovoState(OrderState):
    def pagar(self, order):
        print("Pagamento recebido. O pedido agora está pago.")
        order.estado = PagoState()
    def enviar(self, order):
        print("Não é possível enviar um pedido que ainda não foi pago.")
    def entregar(self, order):
        print("Não é possível entregar um pedido que ainda não foi pago.")
    def cancelar(self, order):
        print("Pedido cancelado com sucesso.")
        order.estado = CanceladoState()


# Estado: Pago
class PagoState(OrderState):
    def pagar(self, order):
        print("O pedido já está pago.")
    def enviar(self, order):
        print("Pedido enviado ao cliente.")
        order.estado = EnviadoState()
    def entregar(self, order):
        print("Não é possível entregar um pedido que ainda não foi enviado.")
    def cancelar(self, order):
        print("Pedido cancelado e pagamento estornado.")
        order.estado = CanceladoState()


# Estado: Enviado
class EnviadoState(OrderState):
    def pagar(self, order):
        print("O pedido já foi pago e enviado.")
    def enviar(self, order):
        print("O pedido já foi enviado.")
    def entregar(self, order):
        print("Entrega confirmada.")
        order.estado = EntregueState()
    def cancelar(self, order):
        print("Não é possível cancelar um pedido que já foi enviado.")


# Estado: Entregue
class EntregueState(OrderState):
    def pagar(self, order):
        print("O pedido já foi finalizado.")
    def enviar(self, order):
        print("O pedido já foi entregue.")
    def entregar(self, order):
        print("O pedido já foi entregue anteriormente.")
    def cancelar(self, order):
        print("Não é possível cancelar um pedido que já foi entregue.")


# Estado: Cancelado
class CanceladoState(OrderState):
    def pagar(self, order):
        print("Não é possível pagar um pedido cancelado.")
    def enviar(self, order):
        print("Não é possível enviar um pedido cancelado.")
    def entregar(self, order):
        print("Não é possível entregar um pedido cancelado.")
    def cancelar(self, order):
        print("O pedido já está cancelado.")


# Classe principal Order
class Order:
    def __init__(self):
        self.estado = NovoState()

    def pagar(self):
        self.estado.pagar(self)
    def enviar(self):
        self.estado.enviar(self)
    def entregar(self):
        self.estado.entregar(self)
    def cancelar(self):
        self.estado.cancelar(self)


# Execução de teste
if __name__ == "__main__":
    pedido = Order()
    print("=== Estado inicial: Novo ===")

    pedido.enviar()
    pedido.pagar()
    pedido.enviar()
    pedido.entregar()
    pedido.cancelar()
