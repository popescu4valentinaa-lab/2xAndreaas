#!/usr/bin/env python
import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

def callback_scan(mesaj_laser):
    global pub_motoare
    front = mesaj_laser.ranges[0]
    right = mesaj_laser.ranges[270]
    left  = mesaj_laser.ranges[90]

    mesaj_viteza = Twist()

    if front < 1.0:
        mesaj_viteza.angular.z = 0.5
    elif right < 1.0:
        mesaj_viteza.angular.z = 0.5
    elif left < 1.0:
        mesaj_viteza.angular.z = -0.5
    else:
        mesaj_viteza.linear.x = 0.2

    pub_motoare.publish(mesaj_viteza)

rospy.init_node('robot_publisher_node')
pub_motoare = rospy.Publisher('/cmd_vel', Twist, queue_size=1)
sub_comenzi = rospy.Subscriber('/scan', LaserScan, callback_scan)
rospy.loginfo("Nodul Publisher a pornit...")
rospy.spin()
