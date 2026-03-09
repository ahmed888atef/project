import rclpy
from rclpy.node import Node
from fleet_system.msg import VehiclePosition, VehicleState
from fleet_system.srv import RequestTask, RequestMove


class VehicleNode(Node):

    def __init__(self, vehicle_id):
        super().__init__('vehicle_' + vehicle_id)
        self.vehicle_id = vehicle_id
        self.x = 0
        self.y = 0
        self.state = "IDLE"

        self.position_pub = self.create_publisher(VehiclePosition, '/vehicle_position', 10)
        self.state_pub = self.create_publisher(VehicleState, '/vehicle_state', 10)

        self.task_client = self.create_client(RequestTask, '/request_task')
        self.move_client = self.create_client(RequestMove, '/request_move')

        self.timer = self.create_timer(1.0, self.loop)

    def publish_position(self):
        msg = VehiclePosition()
        msg.vehicle_id = self.vehicle_id
        msg.x = self.x
        msg.y = self.y
        self.position_pub.publish(msg)

    def publish_state(self):
        msg = VehicleState()
        msg.vehicle_id = self.vehicle_id
        msg.state = self.state
        self.state_pub.publish(msg)

    def loop(self):
        self.publish_position()
        self.publish_state()


def main(args=None):
    import rclpy
    from fleet_system.vehicle_node import VehicleNode

    rclpy.init(args=args)
    node = VehicleNode("1")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()