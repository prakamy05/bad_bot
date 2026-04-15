import rclpy
from rclpy.node import Node

class Perception(Node):
    def __init__(self):
        super().__init__('perception_node')

def main():
    rclpy.init()
    node = Perception()
    rclpy.spin(node)
    rclpy.shutdown()
