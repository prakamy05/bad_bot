import rclpy
from rclpy.node import Node

class Hardware(Node):
    def __init__(self):
        super().__init__('hardware_node')

def main():
    rclpy.init()
    node = Hardware()
    rclpy.spin(node)
    rclpy.shutdown()
