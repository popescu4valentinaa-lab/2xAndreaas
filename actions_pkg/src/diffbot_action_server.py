#!/usr/bin/env python3
import rospy
import actionlib
from actions_pkg.msg import DiffBotAction, DiffBotFeedback, DiffBotResult
from std_msgs.msg import Empty

class DiffBotActionServer(object):

    _feedback = DiffBotFeedback()
    _result = DiffBotResult()

    def __init__(self):
        self._as = actionlib.SimpleActionServer(
            'diffbot_action_server',
            DiffBotAction,
            self.goal_callback,
            False
        )
        self._as.start()
        self.takeoff_pub = rospy.Publisher('/ardrone/takeoff', Empty, queue_size=1)
        self.land_pub = rospy.Publisher('/ardrone/land', Empty, queue_size=1)
        rospy.loginfo("Server pornit!")

    def goal_callback(self, goal):
        rate = rospy.Rate(1)
        rospy.loginfo(f"Goal primit: {goal.command}")

        if goal.command == "TAKEOFF":
            self.takeoff_pub.publish(Empty())
            self._feedback.current_action = "taking off"
        elif goal.command == "LAND":
            self.land_pub.publish(Empty())
            self._feedback.current_action = "landing"

        for i in range(5):
            if self._as.is_preempt_requested():
                self._as.set_preempted()
                return
            self._as.publish_feedback(self._feedback)
            rate.sleep()

        self._as.set_succeeded(self._result)

if __name__ == '__main__':
    rospy.init_node('diffbot_action_server_node')
    DiffBotActionServer()
    rospy.spin()
