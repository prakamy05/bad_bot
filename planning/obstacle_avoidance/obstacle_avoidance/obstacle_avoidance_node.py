import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class ObstacleAvoidance(Node):
    def __init__(self):
        super().__init__('obstacle_avoidance_node')

        # ✅ Parameters
        self.declare_parameter('threshold_distance', 0.8)
        self.declare_parameter('forward_speed', 0.2)
        self.declare_parameter('turn_speed', 0.5)

        self.threshold = self.get_parameter('threshold_distance').value
        self.forward_speed = self.get_parameter('forward_speed').value
        self.turn_speed = self.get_parameter('turn_speed').value

        # ✅ Subscriber
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        # ✅ Publisher
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)

    def scan_callback(self, msg):
        # focus on front (middle of scan)
        front_dist = min(msg.ranges[170:190])

        cmd = Twist()

        if front_dist < self.threshold:
            # 🚧 obstacle detected → turn
            cmd.linear.x = 0.0
            cmd.angular.z = self.turn_speed
            self.get_logger().info(f'Obstacle detected at {front_dist:.2f}m → Turning')
        else:
            # 🚀 clear path → go forward
            cmd.linear.x = self.forward_speed
            cmd.angular.z = 0.0
            self.get_logger().info('Path clear → Moving forward')

        self.publisher.publish(cmd)


def main():
    rclpy.init()
    node = ObstacleAvoidance()
    rclpy.spin(node)
    rclpy.shutdown()
