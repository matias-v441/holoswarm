import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
import json

from iroc_fleet_manager.action import ExecuteMission
from iroc_fleet_manager.srv import ChangeFleetMissionStateSrv, GetMissionPointsSrv
from rosidl_runtime_py.set_message import set_message_fields
import time

class Client(Node):
    def __init__(self):
        super().__init__("fleet_client")
        self._mission_client = ActionClient(self, ExecuteMission, "/gs/iroc_fleet_manager")
        self._state_service_client = self.create_client(ChangeFleetMissionStateSrv, "/gs/iroc_fleet_manager/change_fleet_mission_state")
        self._mission_data_client = self.create_client(GetMissionPointsSrv, "/gs/iroc_fleet_manager/get_mission_data")
        self._action_future = None 
        self._activation_future = None
        self._mission_data_future = None
        self._goal_handle = None

    def start_mission(self):
        self.get_logger().info("Waiting execute action client...")
        self._mission_client.wait_for_server()
        goal = ExecuteMission.Goal()
        #with open("json/missions/two_drones.json", "r", encoding="utf-8") as f:
        #with open("json/missions/one_drone.json", "r", encoding="utf-8") as f:
        #with open("json/missions/coverage.json", "r", encoding="utf-8") as f:
        with open("json/missions/coverage_teme.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            goal.type = data["type"]
            goal.uuid = data["uuid"]
            goal.details = json.dumps(data["details"], ensure_ascii=False)
        self.get_logger().info(f"Sending:{goal}")
        mission_finished = False
        def feedback_cb(msg):
            self.get_logger().info(f'Received feedback: {msg}')
            # if msg.info.progress == 100.0:
            #     global mission_finished
            #     mission_finished = True
        self.get_logger().info("Sending goal")
        self._action_future = self._mission_client.send_goal_async(goal, feedback_callback=feedback_cb)
        self.get_logger().info("Goal sent")
        def result_cb(future):
            self.get_logger().info(f"Result: {future.result()}")
            rclpy.shutdown()
        def done_cb(future):
            goal_handle = future.result()
            if not goal_handle.accepted:
                self.get_logger().info(f'Goal rejected!')
            self.get_logger().info(f'Goal accepted!')
            self._action_future = goal_handle.get_result_async()
            self._action_future.add_done_callback(result_cb)
            self._goal_handle = goal_handle
            # Check
            self._mission_data_client.wait_for_service()
            self.get_logger().info(f'Requesting /gs/iroc_fleet_manager/get_mission_data')
            req = GetMissionPointsSrv.Request()
            self._mission_data_future = self._mission_data_client.call_async(req)
            def data_received(resp):
                self.get_logger().info(f'Received mission data: {resp.result()}')
                for uav in resp.result().mission_goal.robot_goals:
                    poses = []
                    for wp in uav.points:
                        ref = wp.reference
                        poses.append((ref.position.x,ref.position.y,ref.position.z,ref.heading))
                    self.get_logger().info(f'{uav.name}: {poses}')

            self._mission_data_future.add_done_callback(data_received)
            # Activate
            self._state_service_client.wait_for_service()
            req = ChangeFleetMissionStateSrv.Request()
            req.type = 0
            self._activation_future = self._state_service_client.call_async(req)
            def activation_done(resp):
                self.get_logger().info(f'Activation: {resp.result()}')
            self._activation_future.add_done_callback(activation_done)
            # while not mission_finished:
            #     time.sleep(0.1)
            # self.get_logger().info(f'Finished mission. Pausing')
            # req.type = 1
            # self._activation_future = self._state_service_client.call_async(req)
            # self._activation_future.add_done_callback(activation_done)
        self._action_future.add_done_callback(done_cb)


def main(args=None):
    rclpy.init(args=args)
    client = Client()
    client.start_mission()
    rclpy.spin(client)

if __name__=="__main__":
    main()
