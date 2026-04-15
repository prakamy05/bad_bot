import rclpy
from rclpy.node import Node

class Localization(Node):
    def __init__(self):
        super().__init__('localization_node')

def main():
    rclpy.init()
    node = Localization()
    rclpy.spin(node)
    rclpy.shutdown()
