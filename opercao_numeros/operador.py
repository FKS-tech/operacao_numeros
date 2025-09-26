#!/usr/bin/env python3


import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class Operador(Node):
    def __init__(self):
        super().__init__('operador')
        
        self.declare_parameter('operacao', 'soma')

        self.publisher = self.create_publisher(Float32, 'resultado', 10)

        self.sub_a = self.create_subscription(Float32, 'numero_a', self.callback_a, 10)
        self.sub_b = self.create_subscription(Float32, 'numero_b', self.callback_b, 10)

        self.numeroA = None
        self.numeroB = None

    def callback_a(self, msg):
        self.numeroA = msg.data
        self.calcular_resultado()

    def callback_b(self, msg):
        self.numeroB = msg.data
        self.calcular_resultado()

    def calcular_resultado(self):
        if self.numeroA is not None and self.numeroB is not None:
            resultado =Float32()
            operacao = self.get_parameter('operacao').value

            if operacao == 'soma':
                resultado.data = self.numeroA + self.numeroB
            elif operacao == 'subtracao':
                resultado.data = self.numeroA - self.numeroB
            elif operacao == 'multiplicacao':
                resultado.data = self.numeroA * self.numeroB
            elif operacao == 'divisao':
                if self.numeroB != 0:
                    resultado.data = self.numeroA / self.numeroB
                else:
                    self.get_logger().info('Divisão por zero!!')
            else:
                self.get_logger().info(f'Operção "{operacao}" desconhecida.')

            self.publisher.publish(resultado)
            self.get_logger().info(f'O resulado da operação "{operacao}" é: {resultado.data}')

def main(args=None):
    rclpy.init(args=args)
    node = Operador()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print('Nó interrompido pelo Usuario')
    finally:
        if rclpy.ok():
            node.destroy_node()
            rclpy.shutdown()

if __name__ == '__main__':
    main()


