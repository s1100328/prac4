import cv2

def cvt_color(image):
    """
    cv2.COLOR_BGR2BGRA	RGB 轉 RGBA
    cv2.COLOR_BGRA2BGR	RGBA 轉 RGB
    cv2.COLOR_BGR2GRAY	RGB 轉灰階
    cv2.COLOR_BGR2HSV	RGB 轉 HSV
    cv2.COLOR_RGB2HLS	RGB 轉 RSL
    """   
    image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)  # 轉換成灰階影像
    cv2.imshow('change color', image)
    cv2.waitKey(0)
   
if __name__ == "__main__":
    img = cv2.imread('colors.jpg')
    cvt_color(img)