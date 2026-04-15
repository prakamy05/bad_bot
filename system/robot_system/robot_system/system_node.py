import rclpy
from rclpy.node import Node

class System(Node):
    def __init__(self):
        super().__init__('system_node')

def main():
    rclpy.init()
    node = System()
    rclpy.spin(node)
    rclpy.shutdown()
