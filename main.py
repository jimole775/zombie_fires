import pyautogui
import cv2
import numpy as np
from util.scaner import Scaner
from util.match import get_point

cord = get_point('test.png')
print("🚀 ~ cord:", cord)
