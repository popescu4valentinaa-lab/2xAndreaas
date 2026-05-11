#! /usr/bin/env python3
import rospy
from services_package.srv import MoveInCircleAA, MoveInCircleAARequest

rospy.init_node('AA_circle_client')

rospy.wait_for_service('/AA_move_in_circle')

proxy = rospy.ServiceProxy('/AA_move_in_circle', MoveInCircleAA)

request = MoveInCircleAARequest()
request.side = 0.25
request.repetitions = 1

rospy.loginfo("Trimit request la server...")
result = proxy(request)
print("Success:", result.success)
