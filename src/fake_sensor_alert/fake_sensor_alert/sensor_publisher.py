import rclpy
from rclpy.node import Node
from sensor_interfaces.msg import SensorData
import random

class SensorPublisher(Node):
    def __init__(self):
        super().__init__('sensor_publisher')
        self.publisher_ = self.create_publisher(SensorData, '/sensor_data', 10)
        self.timer = self.create_timer(0.5, self.publish_temperature)
    def publish_temperature(self):
        msg = SensorData()
        msg.temperature = random.uniform(20.0, 40.0)
        msg.distance = random.uniform(1.0, 10.0)
        msg.battery = random.randint(0, 100)
        self.publisher_.publish(msg)

def main(args = None):
    rclpy.init(args=args)

    node = SensorPublisher()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
