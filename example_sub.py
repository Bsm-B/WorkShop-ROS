#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MyNode(Node):
	def __init__(self):
		super().__init__("mysub")
		self.get_logger().info("my node Start OK")
		self.sub = self.create_subscription(String, 'demoros', self.listener_callback, 10)

	def listener_callback(self , msg):
		self.get_logger().info(f' We Received : {msg.data}')


            
def main(args=None):
	rclpy.init(args=args)
	node = MyNode()
	rclpy.spin(node)
	rclpy.destroy_node()
	rclpy.shutdown()


if __name__ == '__main__':
	main()
