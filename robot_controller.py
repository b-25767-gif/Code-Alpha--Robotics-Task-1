import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class RobotController(Node):
    def __init__(self):
        super().__init__('robot_controller')
        # Create a publisher to send velocity commands to the 'cmd_vel' topic
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.send_velocity)

    def send_velocity(self):
        msg = Twist()
        msg.linear.x = 0.5  # Move forward at 0.5 m/s
        msg.angular.z = 0.0 # No turning
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing robot movement command')

def main(args=None):
    rclpy.init(args=args)
    robot_node = RobotController()
    rclpy.spin(robot_node) # Keep node running
    robot_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
