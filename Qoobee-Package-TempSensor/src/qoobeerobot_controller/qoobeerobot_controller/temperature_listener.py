#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class MyNode(Node):
	def __init__(self):
		super().__init__("temperature_listener")
		self.get_logger().info("Temperature Listener Start !")
		self.sub = self.create_subscription(Float32, 'temperature', self.listener_callback, 10)

	def listener_callback(self , msg):
		self.get_logger().info(f'Received temperature: {msg.data:.2f} °C')


            
def main(args=None):
	rclpy.init(args=args)
	node = MyNode()
	rclpy.spin(node)
	rclpy.destroy_node()
	rclpy.shutdown()


if __name__ == '__main__':
	main()