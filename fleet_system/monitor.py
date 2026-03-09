import rclpy
from rclpy.node import Node
from fleet_system.msg import VehicleState
import time

class Monitor(Node):

    def __init__(self):
        super().__init__('monitor')

        self.states = {}
        self.last_update = {}

        self.create_subscription(
            VehicleState,
            '/vehicle_state',
            self.state_callback,
            10
        )

        self.timer = self.create_timer(
            5.0,
            self.check
        )

    def state_callback(self,msg):

        self.states[msg.vehicle_id] = msg.state
        self.last_update[msg.vehicle_id] = time.time()

    def check(self):

        print("\n===== MONITOR =====")

        for v,s in self.states.items():

            print(v,s)

            if time.time() - self.last_update[v] > 10:
                print(v,"STUCK")


def main():
    rclpy.init()
    node = Monitor()
    rclpy.spin(node)

if __name__ == '__main__':
    main()