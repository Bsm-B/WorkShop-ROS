#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MyNode(Node):
	def __init__(self):
		super().__init__("mynode")
		self.get_logger().info("my node Start OK")
		self.publisherNode = self.create_publisher(String, 'demoros', 10)
		timer_period = 1  # seconds
		self.timer = self.create_timer(timer_period, self.timer_callback)
		self.counter = 0
	def timer_callback(self):
		msg = String()
		msg.data = f'Hello from session ros count = {self.counter}'
		self.publisherNode.publish(msg)
		self.get_logger().info(f"we send : {msg.data}")
		self.counter += 1
            
def main(args=None):
	rclpy.init(args=args)
	node = MyNode()
	rclpy.spin(node)
	rclpy.destroy_node()
	rclpy.shutdown()


if __name__ == '__main__':
	main()
