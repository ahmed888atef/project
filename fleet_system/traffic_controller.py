import rclpy
from rclpy.node import Node
from fleet_system.srv import RequestMove

class TrafficController(Node):

    def __init__(self):
        super().__init__('traffic_controller')

        self.positions = {}

        self.create_subscription(
            VehiclePosition,
            '/vehicle_position',
            self.position_callback,
            10
        )

        self.create_service(
            RequestMove,
            '/request_move',
            self.handle_move
        )

    def position_callback(self,msg):
        self.positions[msg.vehicle_id] = (msg.x,msg.y)

    def handle_move(self,request,response):

        target = (request.target_x,request.target_y)

        for v,pos in self.positions.items():

            if pos == target:
                response.allowed = False
                return response

        response.allowed = True
        return response


def main():
    rclpy.init()
    node = TrafficController()
    rclpy.spin(node)

if __name__ == '__main__':
    main()