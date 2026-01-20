import pyautogui #控制鼠标
import cv2 #判断图像
import numpy as np
import time
from PIL import ImageChops, ImageGrab
time.sleep(3)
def is_bottom_region_changed(region, wait_time=0.5):        
    """
    检查给定区域的屏幕截图是否变化，用于判断是否已经使页面到底
    """
    screenshot1 = ImageGrab.grab(bbox=region)
    time.sleep(wait_time)
    screenshot2 = ImageGrab.grab(bbox=region)
    return ImageChops.difference(screenshot1, screenshot2).getbbox() is not None

def scroll_to_bottom(step_size=300, pause_time=0.5, max_unchanged_count=11):
    # 设定一个屏幕下部区域用于检测变化
    screen_width, screen_height = pyautogui.size()
    bottom_region = (0, screen_height - 300, screen_width, screen_height)
    unchanged_count = 0  # 记录多少次未检测到变化
    while unchanged_count < max_unchanged_count:
        pyautogui.scroll(-step_size)
        time.sleep(pause_time)
        if not is_bottom_region_changed(bottom_region, wait_time=pause_time):
            # 如果屏幕底部区域没有变化，增加计数
            unchanged_count += 1
        else:
            # 如果屏幕底部区域有变化，重置计数
            unchanged_count = 0
    while True:
        pyautogui.scroll(-step_size)
        time.sleep(pause_time)
        if not is_bottom_region_changed(bottom_region):
            # 如果屏幕底部区域没有变化，说明滚动到底了
            break
for j in range(1111):
    time.sleep(2)
    button_image_path = r"D:\tong\tri.png"
    button_image = cv2.imread(button_image_path, cv2.IMREAD_GRAYSCALE)
    if button_image is None:
        raise ValueError("无法加载按钮图像，请检查路径并确保图像文件存在。")
    button_height, button_width = button_image.shape

    screenshot = pyautogui.screenshot()
    screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2GRAY)
    screen_height, screen_width = screenshot.shape

    if button_height > screen_height or button_width > screen_width:
        raise ValueError("模板图像的大小不能超过待匹配图像的大小。")

    result = cv2.matchTemplate(screenshot, button_image, cv2.TM_CCOEFF_NORMED)

    threshold = 0.5
    locations = np.where(result >= threshold)
    locations = list(zip(*locations[::-1]))

    if locations:
        x, y = locations[0]
        center_x = x + button_width // 2
        center_y = y + button_height // 2
        pyautogui.moveTo(center_x, center_y, duration=0.5)
        pyautogui.click()
    # 加载标志图像
# 加载标志图像
    icon_path = r"D:\tong\complete.png" # #改成你自己的“下一节”标示的截图的路径
    # test = r"D:\tong\test.png" #改成你自己的“测试完成”标示的截图的路径
    dui = r"D:\tong\dui.png"
    a = r"D:\tong\a.png"
    b = r"D:\tong\b.png"
    passf = r"D:\tong\pass.png"
    while(True):
        try:
            f = pyautogui.locateOnScreen(passf,confidence=0.8)
            if(f):
                r=1
                break
        except pyautogui.ImageNotFoundException:
            print("a")
        try:
            # 查找屏幕上的图标
            location = pyautogui.locateOnScreen(icon_path,confidence=0.7)
            if location:
                print('1')
                r=3
                break
            else:
                time.sleep(1)
                
        except pyautogui.ImageNotFoundException:
            print("未找到图像，等待一...")
            time.sleep(1)
        except Exception as e:
            print(f"发生错误: {e}")
            time.sleep(30)
        
        try:
            location1 = pyautogui.locateOnScreen(test,confidence=0.7)
            if location1:
                while True:
                    try:
                        t = pyautogui.locateOnScreen(dui,confidence=0.7)
                        break
                    except:
                        try:
                            t1 = pyautogui.locateOnScreen(a,confidence=0.7)
                        except pyautogui.ImageNotFoundException:
                            t1 = pyautogui.locateOnScreen(b,confidence=0.7)
                        
            else:
                time.sleep(1)
        except pyautogui.ImageNotFoundException:
            print("正常运行")
            time.sleep(1)
        except Exception as e:
            print(f"发生错误: {e}")
            time.sleep(30)

    time.sleep(2)   
    print(r)
    if r:
        for i in range(r):
            pyautogui.moveTo(666, 666, duration=0.5)
            scroll_to_bottom()
            print("bt")
            time.sleep(1)
            button_image_path = r"D:\tong\next.png"

            # 加载按钮图像
            button_image = cv2.imread(button_image_path, cv2.IMREAD_GRAYSCALE)
            if button_image is None:
                raise ValueError("无法加载按钮图像，请检查路径并确保图像文件存在。")
            button_height, button_width = button_image.shape

            # 截取屏幕图像
            screenshot = pyautogui.screenshot()
            screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2GRAY)
            screen_height, screen_width = screenshot.shape

            # 检查大小
            if button_height > screen_height or button_width > screen_width:
                raise ValueError("模板图像的大小不能超过待匹配图像的大小。")

            # 使用cv2.matchTemplate匹配图像
            result = cv2.matchTemplate(screenshot, button_image, cv2.TM_CCOEFF_NORMED)

            # 设置匹配的阈值
            threshold = 0.5
            locations = np.where(result >= threshold)
            locations = list(zip(*locations[::-1]))

            if locations:
                # 获取第一个匹配的坐标
                x, y = locations[0]

                # 计算按钮的中心
                center_x = x + button_width // 2
                center_y = y + button_height // 2

                # 移动鼠标到按钮中心并点击
                pyautogui.moveTo(center_x, center_y, duration=0.5)
                pyautogui.click()
            time.sleep(1)