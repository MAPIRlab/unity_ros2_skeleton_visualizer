from enum import Enum
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2, PointField, Image
import sensor_msgs_py.point_cloud2 as pc2
import numpy as np
import cv2
import mediapipe as mp
from cv_bridge import CvBridge
import matplotlib.pyplot as plt



class Landmark(Enum):
  NOSE = 0
  LEFT_EYE_INNER = 1
  LEFT_EYE = 2
  LEFT_EYE_OUTER = 3
  RIGHT_EYE_INNER = 4
  RIGHT_EYE = 5
  RIGHT_EYE_OUTER = 6
  LEFT_EAR = 7
  RIGHT_EAR = 8
  MOUTH_LEFT = 9
  MOUTH_RIGHT = 10
  LEFT_SHOULDER = 11
  RIGHT_SHOULDER = 12
  LEFT_ELBOW = 13
  RIGHT_ELBOW = 14
  LEFT_WRIST = 15
  RIGHT_WRIST = 16
  LEFT_PINKY = 17
  RIGHT_PINKY = 18
  LEFT_INDEX = 19
  RIGHT_INDEX = 20
  LEFT_THUMB = 21
  RIGHT_THUMB = 22
  LEFT_HIP = 23
  RIGHT_HIP = 24
  LEFT_KNEE = 25
  RIGHT_KNEE = 26
  LEFT_ANKLE = 27
  RIGHT_ANKLE = 28
  LEFT_HEEL = 29
  RIGHT_HEEL = 30
  LEFT_FOOT_INDEX = 31
  RIGHT_FOOT_INDEX = 32

class graph ():
    print("input the number of landmarks you want to show")
    N = int(input())
     
    ls = []
    print("Which ones?")
    values = []
    for i in range(0,N):
        ele = input()
        if ele.isdigit():
            ls.append(f'{str(ele)}:')
        else:
            ele = Landmark[ele.upper()].value
            ls.append(f'{str(ele)}:')
        
        values.append([])
    file = open("/home/enrique/ros2_ws/src/detection_person/detection_person/Data", "r")
    #file = open("/home/enrique/Data", "r")
    lines = list(file)
    for line in lines:
        #print(lines)
        
        a = line.strip('\n') 
        
        #print(line)
        l= 0
        for i in ls:
            
            if a.startswith(i): 
                values[l].append(a)
            l= l + 1
     
    n = 0
    for i in values:
        parts = []
        
        for j in i:
            part = j.split(':')
            parts.append(part[1])
        t = []
        x = []
        y = []
        z = []
        l = 0
        
        for j in parts:
            a = j.strip('[ ]')
            
            a = a.split(', ')
            if (float(a[0]) != -100 ):
                x.append(float(a[0]))
                y.append(-float(a[1]))
                z.append(float(a[2]))
            else:
                x.append(None)
                y.append(None)
                z.append(None)
            t.append(l)
            l = l+1
        plt.figure(n)
        plt.plot(t, x, label = "line x")
        plt.plot(t, y, label = "line y")
        plt.plot(t, z, label = "line z")
        plt.title(f'{Landmark(int(part[0])).name}')
        plt.legend()
        n= n + 1
    plt.show()
    file.close







