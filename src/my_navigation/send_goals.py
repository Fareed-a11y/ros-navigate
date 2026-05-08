#!/usr/bin/env python3

import rospy
import actionlib
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal

def move_to_goal(x, y):
    client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
    client.wait_for_server()

    goal = MoveBaseGoal()
    goal.target_pose.header.frame_id = "map"
    goal.target_pose.header.stamp = rospy.Time.now()

    goal.target_pose.pose.position.x = x
    goal.target_pose.pose.position.y = y
    goal.target_pose.pose.orientation.w = 1.0

    print(f"Going to ({x}, {y})")
    client.send_goal(goal)

    client.wait_for_result()

    if client.get_state() == 3:
        print("Reached goal!")
    else:
        print("Failed to reach goal.")

if __name__ == "__main__":
    rospy.init_node('send_5_goals')

    goals = [
        (1.8, 0.11),
        (0.5, 1.64),
        (-0.7, -1.7),
        (-1.4, 1.4),
        (0.5, -0.39)
    ]

    for g in goals:
        move_to_goal(g[0], g[1])
