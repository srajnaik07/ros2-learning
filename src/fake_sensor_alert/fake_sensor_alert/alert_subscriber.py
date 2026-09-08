import rclpy
from rclpy.node import Node
from sensor_interfaces.msg import SensorData
class AlertSubscriber(Node):
    def __init__(self):
        super().__init__('alert_subscriber')
        self.declare_parameter('threshold', 35.0)
        self.threshold = self.get_parameter('threshold').value
        self.subscription = self.create_subscription(
           SensorData,
           '/sensor_data',
           self.temperature_callback,
           10
         )
    def temperature_callback(self, msg):
        temperature = msg.temperature
        distance = msg.distance
        battery = msg.battery
        print(f"Temperature: {temperature:.2f}")
        print(f"Distance: {distance:.2f}")
        print(f"Battery: {battery}")

        if temperature > self.threshold:
             print("HIGH TEMPERATURE!!")
def main(args=None):
    rclpy.init(args=args)

    node = AlertSubscriber()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
