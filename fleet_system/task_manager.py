import rclpy
from rclpy.node import Node
from fleet_system.srv import RequestTask
import random
from fleet_system.vehicle_node import VehicleNode

class TaskManager(Node):

    def __init__(self):
        super().__init__('task_manager')

        self.tasks = []
        self.completed = 0

        for i in range(10):
            self.tasks.append({
                "pickup": (random.randint(0,7), random.randint(0,7)),
                "drop": (random.randint(0,7), random.randint(0,7))
            })

        self.srv = self.create_service(
            RequestTask,
            '/request_task',
            self.handle_request
        )

    def handle_request(self, request, response):

        if len(self.tasks) == 0:
            response.assigned = False
            return response

        task = self.tasks.pop(0)

        response.assigned = True
        response.pickup_x = task["pickup"][0]
        response.pickup_y = task["pickup"][1]
        response.drop_x = task["drop"][0]
        response.drop_y = task["drop"][1]

        self.get_logger().info(
            f"Task assigned to {request.vehicle_id}"
        )

        return response


def main():
    import rclpy
    from rclpy.node import Node

    rclpy.init()
    node = TaskManagerNode()  # or however your node is defined
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()