import rclpy
from rclpy.node import Node

class Control(Node):
    def __init__(self):
        super().__init__('control_node')

def main():
    rclpy.init()
    node = Control()
    rclpy.spin(node)
    rclpy.shutdown()
