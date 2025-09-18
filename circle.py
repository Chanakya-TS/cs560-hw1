import rclpy
from geometry_msgs.msg import Twist
import time
import math

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('circle_publisher')
    publisher = node.create_publisher(Twist, '/turtle1/cmd_vel', 10)
    
    msg = Twist()
    msg.linear.x = 2.0
    msg.angular.z = 1.5
    
    # Run for the time it takes to make one full circle
    duration = (2 * math.pi) / msg.angular.z
    end_time = time.time() + duration
    
    while time.time() < end_time:
        publisher.publish(msg)
        time.sleep(0.02) # Small sleep to avoid busy-looping

    # Stop the turtle
    publisher.publish(Twist()) 
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

