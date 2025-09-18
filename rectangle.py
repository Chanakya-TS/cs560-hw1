import rclpy
from geometry_msgs.msg import Twist
import time
import math

def publish_twist(publisher, linear_x, angular_z, duration):
    """Publishes a Twist message for a specific duration."""
    msg = Twist()
    msg.linear.x = float(linear_x)
    msg.angular.z = float(angular_z)
    end_time = time.time() + duration
    
    while time.time() < end_time:
        publisher.publish(msg)
        time.sleep(0.02)
    publisher.publish(Twist()) # Stop motion after the timed event

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('minimal_rectangle_publisher')
    publisher = node.create_publisher(Twist, '/turtle1/cmd_vel', 10)
    time.sleep(1) # Wait for publisher to be ready

    # Rectangle parameters
    long_side_duration = 2.0  # seconds
    short_side_duration = 1.0 # seconds
    turn_duration = math.pi / 2 / 1.5 # 90 degrees at 1.5 rad/s

    for _ in range(2):
        publish_twist(publisher, 2.0, 0.0, long_side_duration)
        publish_twist(publisher, 0.0, 1.5, turn_duration)
        publish_twist(publisher, 2.0, 0.0, short_side_duration)
        publish_twist(publisher, 0.0, 1.5, turn_duration)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

