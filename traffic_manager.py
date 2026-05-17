#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose2D
from std_msgs.msg import Int32
import math


class TrafficManager(Node):

    def __init__(self):
        super().__init__('traffic_manager')

        self.robot_positions = {}
        self.robot_priorities = {}

        self.safety_distance = 2.0

        self.create_subscription(
            Pose2D,
            '/robot_1/pose',
            self.robot1_pose_callback,
            10
        )

        self.create_subscription(
            Int32,
            '/robot_1/priority',
            self.robot1_priority_callback,
            10
        )

        self.create_subscription(
            Pose2D,
            '/robot_2/pose',
            self.robot2_pose_callback,
            10
        )

        self.create_subscription(
            Int32,
            '/robot_2/priority',
            self.robot2_priority_callback,
            10
        )

        self.get_logger().info('Traffic Manager Started')

    def robot1_pose_callback(self, msg):
        self.robot_positions['robot_1'] = (msg.x, msg.y)
        self.check_traffic()

    def robot1_priority_callback(self, msg):
        self.robot_priorities['robot_1'] = msg.data

    def robot2_pose_callback(self, msg):
        self.robot_positions['robot_2'] = (msg.x, msg.y)
        self.check_traffic()

    def robot2_priority_callback(self, msg):
        self.robot_priorities['robot_2'] = msg.data

    def check_traffic(self):

        if len(self.robot_positions) < 2:
            return

        if len(self.robot_priorities) < 2:
            return

        x1, y1 = self.robot_positions['robot_1']
        x2, y2 = self.robot_positions['robot_2']

        distance = math.sqrt(
            (x2 - x1)**2 +
            (y2 - y1)**2
        )

        priority1 = self.robot_priorities['robot_1']
        priority2 = self.robot_priorities['robot_2']

        self.get_logger().info(
            f'Distance Between Robots: {distance:.2f}'
        )

        if distance < self.safety_distance:

            if priority2 > priority1:

                self.get_logger().warn(
                    '[DANGER] Robot 1 must YIELD to Robot 2!'
                )

            elif priority1 > priority2:

                self.get_logger().warn(
                    '[DANGER] Robot 2 must YIELD to Robot 1!'
                )

            else:

                self.get_logger().info(
                    '[CLEAR] Same Priority'
                )

        else:

            self.get_logger().info(
                '[CLEAR] Safe Distance Maintained'
            )


def main(args=None):
    rclpy.init(args=args)

    node = TrafficManager()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()