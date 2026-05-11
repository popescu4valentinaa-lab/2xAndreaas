#! /usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from services_package.srv import MoveInCircleAA, MoveInCircleAAResponse

pub = None

def make_circle(side, repetitions):
    vel = Twist()
    vel.linear.x = side
    vel.angular.z = 1.0
    for i in range(repetitions):
        start = rospy.Time.now()
        while rospy.Time.now() - start < rospy.Duration(6.28):
            pub.publish(vel)
            rospy.sleep(0.1)
    vel.linear.x = 0.0
    vel.angular.z = 0.0
    pub.publish(vel)
    return True

def handle_move_in_circle(request):
    rospy.loginfo("Incep miscarea in cerc!")
    response = MoveInCircleAAResponse()
    response.success = make_circle(request.side, request.repetitions)
    return response

rospy.init_node('AA_circle_server')
pub = rospy.Publisher('/diffbot/mobile_base_controller/cmd_vel', Twist, queue_size=1)
rospy.sleep(1)
rospy.Service('/AA_move_in_circle', MoveInCircleAA, handle_move_in_circle)
rospy.loginfo("Serverul /AA_move_in_circle este pornit!")
rospy.spin()
