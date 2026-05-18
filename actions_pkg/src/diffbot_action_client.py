#!/usr/bin/env python3
import rospy
import actionlib
from actions_pkg.msg import DiffBotAction, DiffBotGoal

def feedback_callback(feedback):
    rospy.loginfo(f"Feedback: {feedback.current_action}")

def main():
    rospy.init_node('diffbot_action_client_node')
    
    client = actionlib.SimpleActionClient('diffbot_action_server', DiffBotAction)
    
    rospy.loginfo("Astept serverul...")
    client.wait_for_server()
    rospy.loginfo("Server gasit!")
    
    goal = DiffBotGoal()
    goal.command = "TAKEOFF"
    
    client.send_goal(goal, feedback_cb=feedback_callback)
    
    while not client.wait_for_result():
        rospy.loginfo("Actiunea e in desfasurare...")
    
    rospy.loginfo("Gata!")

if __name__ == '__main__':
    main()
