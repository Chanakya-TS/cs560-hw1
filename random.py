import rclpy
from turtlesim.srv import SetPen, TeleportAbsolute
from std_srvs.srv import Empty
import time

def call_service(node, client, request):
    """Helper function to call a service synchronously."""
    while not client.wait_for_service(timeout_sec=1.0):
        node.get_logger().info('Service not available, waiting again...')
    future = client.call_async(request)
    rclpy.spin_until_future_complete(node, future)

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('minimal_arrow_drawer')

    # Create clients
    pen_client = node.create_client(SetPen, '/turtle1/set_pen')
    teleport_client = node.create_client(TeleportAbsolute, '/turtle1/teleport_absolute')

    # --- Helper functions for services ---
    def set_pen(is_off):
        call_service(node, pen_client, SetPen.Request(off=is_off, width=2))

    def teleport(x, y):
        call_service(node, teleport_client, TeleportAbsolute.Request(x=float(x), y=float(y)))

    # --- Drawing Logic ---
    # 1. Lift pen and go to the start of the arrow shaft
    set_pen(is_off=True)
    teleport(3, 5.5)

    # 2. Draw the arrow shaft
    set_pen(is_off=False)
    teleport(8, 5.5)

    # 3. Draw the top part of the arrowhead
    teleport(7, 6.5)

    # 4. Lift pen, go back to the tip, and draw the bottom part
    set_pen(is_off=True)
    teleport(8, 5.5)
    set_pen(is_off=False)
    teleport(7, 4.5)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

