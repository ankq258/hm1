import sys
import cv2 
import tkinter as tk 
from PIL import Image, ImageTk


def show_clicked(event, x,y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cur_points.append((x,y))

if len(sys.argv)<2:
    print('Укажите источник')
    sys.exit(1)

source = sys.argv[1]
if source.isdigit():
    source = int(source)

cap = cv2.VideoCapture(source)
stat, frame = cap.read()
frame = cv2.resize(frame,(700,400))

cur_points=[]

cv2.namedWindow(winname ='myWindow')
cv2.setMouseCallback('myWindow', show_clicked,param = cur_points)


while (True):
    status, frame = cap.read()
    frame = cv2.resize(frame, (700,400))
    for point in cur_points:
        cv2.rectangle(frame, (point[0]-20,point[1]-20),(point[0]+20,point[1]+20), (0,0,255) , 2)
    cv2.imshow('myWindow', frame)
    key = cv2.waitKey(1)
    if key & 0xFF == ord('q'):
        break
    if key & 0xFF == ord('c'):
        cur_points.clear()
cap.release()
cv2.destroyAllWindows()



