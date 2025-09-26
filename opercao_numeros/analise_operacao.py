#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class AnaliseOperacao(Node):
    def __init__(self):
        super().__init__('analise_operacao')

        self.sub_a = self.create_subscription(Float32, 'numero_a', self.numero_a, 10)
        self.sub_b = self.create_subscription(Float32, 'numero_b', self.numero_b, 10)
        self.sub_result = self.create_subscription(Float32, 'resultado', self.result, 10)

        self.a= None
        self.b= None
        self.r= None

    def numero_a(self, msg):
        self.a = float(msg.data)

    def numero_b(self, msg):
        self.b = float(msg.data)

    def result(self, msg):
        self.r = float(msg.data)
        self.analise()


    def analise(self):

        if self.a is not None and self.b is not None:
            conclusao = None

            if abs((self.a + self.b) - self.r) < 1e-6:
                conclusao = 'soma'
            elif abs((self.a - self.b) - self.r) < 1e-6:
                conclusao = 'subtração'
            elif abs((self.a * self.b) - self.r) < 1e-6:
                conclusao = 'multiplicação'
            elif self.b != 0 and abs((self.a / self.b) - self.r) < 1e-6 :
                conclusao = 'divisão'
            else:
                self.get_logger().info('Erro!')
                return

            self.get_logger().info(f'A operação em andamento é: {conclusao}')


def main(args=None):
    rclpy.init(args=args)
    node = AnaliseOperacao()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print('O nó foi interrompido pelo Usuário')
    finally:
        if rclpy.ok():
            node.destroy_node()
            rclpy.shutdown()

if __name__ == '__main__':
    main()
