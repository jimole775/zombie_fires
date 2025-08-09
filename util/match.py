#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pyautogui
import cv2
import numpy as np
def get_point(img_src):
    """
    给外部提供一个方法，入参是当前项目的资源地址，
    截屏当前屏幕，在当前屏幕的页面中，匹配入参提供的图片，返回图片的坐标

    :param img_src: 当前项目的资源地址，指向要匹配的图片文件
    :return: 匹配到的图片中心坐标 (x, y)，若未匹配到则返回 None
    """
    try:
        # 截屏当前屏幕
        screenshot = pyautogui.screenshot()
        screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        
        # 读取要匹配的图片
        template = cv2.imread(img_src, cv2.IMREAD_COLOR)
        if template is None:
            raise FileNotFoundError(f"无法读取图片文件: {img_src}")
        
        # 获取模板图片的高度和宽度
        h, w = template.shape[:2]
        
        # 使用模板匹配
        result = cv2.matchTemplate(screenshot, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        print(f"匹配结果: {max_val}")
        # 设置匹配阈值
        threshold = 0.8
        if max_val >= threshold:
            # 计算图片中心坐标
            center_x = max_loc[0] + w // 2
            center_y = max_loc[1] + h // 2
            return (center_x, center_y)
        return None
    except Exception as e:
        print(f"ddd: {e}")
        return None
