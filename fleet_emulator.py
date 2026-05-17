#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose2D
from std_msgs.msg import Int32
import random


class FleetEmulator(Node):

    def __init__(self):
        super().__init__('fleet_emulator')

        self.robot1_pose_pub = self.create_publisher(
            Pose2D,
            '/robot_1/pose',
            10
        )

        self.robot1_priority_pub = self.create_publisher(
            Int32,
            '/robot_1/priority',
            10
        )

        self.robot2_pose_pub = self.create_publisher(
            Pose2D,
            '/robot_2/pose',
            10
        )

        self.robot2_priority_pub = self.create_publisher(
            Int32,
            '/robot_2/priority',
            10
        )

        self.timer = self.create_timer(0.1, self.publish_robot_data)

        self.get_logger().info('Fleet Emulator Started')

    def publish_robot_data(self):

        robot1_pose = Pose2D()
        robot1_pose.x = random.uniform(0.0, 10.0)
        robot1_pose.y = random.uniform(0.0, 10.0)
        robot1_pose.theta = 0.0

        robot1_priority = Int32()
        robot1_priority.data = 1

        self.robot1_pose_pub.publish(robot1_pose)
        self.robot1_priority_pub.publish(robot1_priority)

        robot2_pose = Pose2D()
        robot2_pose.x = random.uniform(0.0, 10.0)
        robot2_pose.y = random.uniform(0.0, 10.0)
        robot2_pose.theta = 0.0

        robot2_priority = Int32()
        robot2_priority.data = 5

        self.robot2_pose_pub.publish(robot2_pose)
        self.robot2_priority_pub.publish(robot2_priority)

        self.get_logger().info(
            f'Robot1 -> x:{robot1_pose.x:.2f}, '
            f'y:{robot1_pose.y:.2f}, '
            f'priority:{robot1_priority.data}'
        )

        self.get_logger().info(
            f'Robot2 -> x:{robot2_pose.x:.2f}, '
            f'y:{robot2_pose.y:.2f}, '
            f'priority:{robot2_priority.data}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = FleetEmulator()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()