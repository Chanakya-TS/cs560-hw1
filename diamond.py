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
    publisher.publish(Twist()) # Stop motion

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('minimal_diamond_publisher')
    publisher = node.create_publisher(Twist, '/turtle1/cmd_vel', 10)
    time.sleep(1)

    side_duration = 1.0  # seconds
    turn_speed = 1.5 # rad/s
    
    # Exterior angles: 60 degrees, 120, 60, 120
    turn_durations = [
        math.radians(60) / turn_speed,
        math.radians(120) / turn_speed,
    ]

    for i in range(2):
        publish_twist(publisher, 2.0, 0.0, side_duration)
        publish_twist(publisher, 0.0, turn_speed, turn_durations[0])
        publish_twist(publisher, 2.0, 0.0, side_duration)
        publish_twist(publisher, 0.0, turn_speed, turn_durations[1])
        
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

