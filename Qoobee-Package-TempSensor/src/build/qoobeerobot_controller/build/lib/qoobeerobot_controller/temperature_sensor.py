#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class MyNode(Node):
	def __init__(self):
		super().__init__("temperature_sensor")
		self.get_logger().info("Temperature Sensor Start !")
		self.publisherNode = self.create_publisher(Float32, 'temperature', 10)
		timer_period = 1  # seconds
		self.timer = self.create_timer(timer_period, self.timer_callback)
		self.counter = 0
	def timer_callback(self):
		msg = Float32()
		msg.data = random.uniform(20.0, 30.0) #fake data
		self.publisherNode.publish(msg)
		self.get_logger().info(f'Temperature: {msg.data:.2f} °C')
            
def main(args=None):
	rclpy.init(args=args)
	node = MyNode()
	rclpy.spin(node)
	rclpy.destroy_node()
	rclpy.shutdown()


if __name__ == '__main__':
	main()