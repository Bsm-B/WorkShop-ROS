#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class MyNode(Node):
	def __init__(self):
		super().__init__("draw_node")
		self.get_logger().info("Draw Start")
		self.publisherNode = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
		timer_period = 1  # seconds
		self.timer = self.create_timer(timer_period, self.timer_callback)

		 

	def timer_callback(self):
		msg = Twist()
		msg.linear.x = 2.0
		msg.angular.z = 1.0
		self.publisherNode.publish(msg)
		self.get_logger().info(f"send info {msg.linear} , {msg.angular}")


            
def main(args=None):
	rclpy.init(args=args)
	node = MyNode()
	rclpy.spin(node)
	rclpy.destroy_node()
	rclpy.shutdown()


if __name__ == '__main__':
	main()
	
