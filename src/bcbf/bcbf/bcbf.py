import rclpy
from rclpy.node import Node

from std_msgs.msg import String
from geometry_msgs.msg import Twist, Vector3


class BCBFCalculator(Node):

    def __init__(self):
        super().__init__('bcbf_node')
        self.get_logger().info('BCBF NODE INITIALIZING')
        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel_opt',
            self.listener_callback,
            10)

        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)

        # prevent unused variable warning
        self.publisher_
        self.subscription


    def publish_u_opt(self, u_nom_msg):
        lin = Vector3()
        ang = Vector3()
        lin.x, lin.y, lin.z = 0., 0., 0.
        ang.x, ang.y, ang.z = 0., 0., 2.
        u_opt_msg = Twist()
        u_opt_msg.linear, u_opt_msg.angular = u_nom_msg.linear, ang
        self.publisher_.publish(u_opt_msg)
        self.get_logger().info(f' We are sooo Publishing: {u_opt_msg}')

    def listener_callback(self, u_nom_msg: Twist):
        self.get_logger().info(f'I heard: {u_nom_msg}')
        # here begin bcbf eval process
        # then republish 
        self.publish_u_opt(u_nom_msg)


def main(args=None):
    rclpy.init(args=args)

    bcbf_node_obj = BCBFCalculator()

    rclpy.spin(bcbf_node_obj)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    bcbf_node_obj.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()