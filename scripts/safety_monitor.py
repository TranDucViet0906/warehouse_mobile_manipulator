#!/usr/bin/env python3
import rospy
from sensor_msgs.msg import LaserScan

def scan_callback(msg):
    # Lấy danh sách các khoảng cách hợp lệ
    valid_ranges = [r for r in msg.ranges if msg.range_min < r < msg.range_max]
    if valid_ranges:
        min_distance = min(valid_ranges)
        if min_distance < 0.3:
            rospy.logwarn("\n" + "="*50 + f"\nWARNING: TOO CLOSE TO OBSTACLE (< 0.3m) | Min Dist: {min_distance:.2f}m\n" + "="*50)

def main():
    rospy.init_node('safety_monitor_node')
    rospy.Subscriber('/scan', LaserScan, scan_callback)
    rospy.spin()

if __name__ == '__main__':
    main()
