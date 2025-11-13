import cv2
import numpy as np

def draw_line(image):
    """
    cv2.line(img, pt1, pt2, color, thickness)
    img: 來源影像
    pt1: 起始點座標 
    pt2: 結束點座標
    color: 線條顏色，使用 BGR
    thickness: 線條粗細，預設 1
    """
    cv2.line(image,(50,50),(250,250),(184,184,229),5) # 繪製線條 粉
    cv2.line(image, (50,100), (330,100), (255,228,107), 3) # x軸由左到右 y軸由上到下 藍
    cv2.line(image, (75,150), (350,50), (255,107,211), 15) # 紫
    cv2.imshow("line", image)
    cv2.waitKey(0)                             
    cv2.destroyAllWindows()

def draw_arrow(image):
    """
    cv2.arrowedLine(img, pt1, pt2, color, thickness, tipLength)
    pt1: 起始點座標 
    pt2: 結束點座標
    color: 線條顏色，使用 BGR
    thickness: 線條粗細，預設 1
    tipLength: 箭頭長度，預設 0.1 ( 箭頭線條長度 x 0.1 )
    """
    cv2.arrowedLine(image,(50,50),(250,250),(184,184,229),5)  # 繪製箭頭線條
    cv2.arrowedLine(image,(50,250),(250,50),(184,184,229),5)
    cv2.imshow("arrow", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def draw_rectangle(image):
    """
    cv2.rectangle(img, pt1, pt2, color, thickness)
    pt1: 左上座標 
    pt2: 右下座標
    thickness: 線條粗細，預設 1，設定 -1 表示填滿
    """
    cv2.rectangle(image,(50,50),(250,250),(184,184,229),5)  # 繪製正方形 5改成-1會變成實心圖形
    """
    也可以使用 numpy 將中間 200x200 的陣列內容改成 [184,184,229]
    img = np.zeros((300,300,3), dtype='uint8')
    img[50:250, 50:250] = [184,184,229] 
    """
    cv2.imshow("rectangle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def draw_circle(image):
    """
    cv2.circle(img, center, radius, color, thickness)
    center: 中心點座標
    radius: 半徑
    thickness: 線條粗細，預設 1，設定 -1 表示填滿
    """
    cv2.circle(image,(150,150),100,(0,0,255),5)  # 繪製圓形
    cv2.imshow("circle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
   
def draw_ellipse(image):
    """
    cv2.ellipse(img, center, axes, angle, startAngle, endAngle, color, thickness)
    # img 來源影像
    # center 中心點座標
    # axes 長軸與短軸
    # angle 轉向角度，正值逆時針，負值順時針
    # startAngle 起始角度，endAngle 結束角度，範圍 0～360
    # color 線條顏色，使用 BGR
    # thickness 線條粗細，預設 1，設定 -1 表示填滿
    """
    cv2.ellipse(image,(150,150),(100,50),45,0,360,(0,0,255),5)
    cv2.ellipse(image,(150,150),(30,100),90,0,360,(255,150,0),5)
    cv2.ellipse(image,(150,150),(20,120),30,0,360,(0,255,255),5)
    cv2.imshow("window's name", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def draw_polygon(image):
    """
    cv2.polylines(img, pts, isClosed, color, thickness)
    pts: 座標陣列 ( 使用 numpy 陣列 )
    isClosed: 多邊形是否閉合，True 閉合，False 不閉合
    thickness: 線條粗細，預設 1
    """
    pts = np.array([[150,50],[250,100],[150,250],[50,100]])   # 產生座標陣列
    cv2.polylines(image,[pts],False,(0,0,255),5)   # 繪製多邊形
    cv2.imshow("polygon", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def draw_fillpoly(image):
    """
    cv2.fillPoly(img, pts, color)
    pts: 座標陣列 (使用 numpy 陣列)
    """
    pts = np.array([[150,50],[250,100],[150,250],[50,100]])
    cv2.fillPoly(image,[pts],(0,0,255)) # 繪製被填滿多邊形
    cv2.imshow("filled poly", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    img = np.zeros((300,300,3), dtype='uint8') # 繪製 300x300 的黑色畫布

    # draw_line(img)
    # draw_arrow(img)
    # draw_rectangle(img)
    # draw_circle(img)
    # draw_ellipse(img)
    # draw_polygon(img)
    draw_fillpoly(img)




