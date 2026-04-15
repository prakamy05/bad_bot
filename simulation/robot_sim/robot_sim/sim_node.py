import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import random

class Sim(Node):
    def __init__(self):
        super().__init__('sim_node')

        self.publisher = self.create_publisher(LaserScan, '/scan', 10)
        self.timer = self.create_timer(0.5, self.publish_scan)

    def publish_scan(self):
        msg = LaserScan()
        msg.ranges = [random.uniform(0.5, 5.0) for _ in range(360)]

        # occasionally simulate obstacle
        if random.random() < 0.3:
            msg.ranges[180] = 0.3  # obstacle in front

        self.publisher.publish(msg)

def main():
    rclpy.init()
    node = Sim()
    rclpy.spin(node)
    rclpy.shutdown()
