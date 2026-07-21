#!/usr/bin/env python3
import rospy
import tf2_ros

if __name__ == '__main__':
    rospy.init_node('dynamic_tf_listener')

    tfBuffer = tf2_ros.Buffer()
    listener = tf2_ros.TransformListener(tfBuffer)

    rate = rospy.Rate(10.0)
    while not rospy.is_shutdown():
        try:
            trans = tfBuffer.lookup_transform('odom', 'gripper_touchpoint', rospy.Time(0))
            x = trans.transform.translation.x
            y = trans.transform.translation.y
            z = trans.transform.translation.z
            rospy.loginfo("Gripper position in 'odom': x=%.2f, y=%.2f, z=%.2f", x, y, z)
        except (tf2_ros.LookupException, tf2_ros.ConnectivityException, tf2_ros.ExtrapolationException) as e:
            rospy.logwarn_throttle(2.0, f"Waiting for TF... ({e})")
        
        rate.sleep()
