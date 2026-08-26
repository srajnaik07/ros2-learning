import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class SensorPublisher(Node):
    def __init__(self):
        super().__init__('sensor_publisher')
        self.publisher_ = self.create_publisher(Float32, '/temperature', 10)
        self.timer = self.create_timer(0.5, self.publish_temperature)
    def publish_temperature(self):
        msg = Float32()
        msg.data = random.uniform(20.0, 40.0)
        self.publisher_.publish(msg)

def main(args = None):
    rclpy.init(args=args)

    node = SensorPublisher()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
