#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

class TopicsQuiz:
    def __init__(self):
        rospy.init_node('topics_quiz_node')
        
        # Publisher pentru a mișca robotul
        self.pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)
        
        # Subscriber pentru a citi laserul
        self.sub = rospy.Subscriber('/scan', LaserScan, self.callback)
        
        self.move = Twist()
        rospy.spin()

    def callback(self, msg):
        # Valorile laserului (indexul depinde de configurarea robotului, de obicei:
        # Centru: len/2 sau 360, Dreapta: 0, Stânga: 719)
        # Adaptăm valorile pentru un scanner standard de 720 puncte:
        front = msg.ranges[360]
        right = msg.ranges[0]
        left = msg.ranges[719]

        # Logica din cerință:
        if front > 1.0:
            # Mergi înainte
            self.move.linear.x = 0.2
            self.move.angular.z = 0.0
        
        if front < 1.0:
            # Obstacol în față -> Întoarce la stânga
            self.move.linear.x = 0.0
            self.move.angular.z = 0.3
            
        if right < 1.0:
            # Obstacol la dreapta -> Întoarce la stânga
            self.move.linear.x = 0.0
            self.move.angular.z = 0.3
            
        if left < 1.0:
            # Obstacol la stânga -> Întoarce la dreapta
            self.move.linear.x = 0.0
            self.move.angular.z = -0.3

        self.pub.publish(self.move)

if __name__ == '__main__':
    try:
        TopicsQuiz()
    except rospy.ROSInterruptException:
        pass
        
