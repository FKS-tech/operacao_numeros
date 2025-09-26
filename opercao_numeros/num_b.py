#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class Num_b(Node):
    def __init__(self):
        super().__init__('num_b')
        self.publisher = self.create_publisher(Float32, 'numero_b', 10)
        self.timer = self.create_timer(2.0, self.timer_callback)
        self.numero = float(10)

    def timer_callback(self):
        msg = Float32()
        msg.data = self.numero
        self.publisher.publish(msg)
        self.get_logger().info(f'O numero publicado é: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = Num_b()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print('Nó interrompido pelo usuario')
    finally:
        if rclpy.ok():
            node.destroy_node()
            rclpy.shutdown()

if __name__ == '__main__':
    main()
