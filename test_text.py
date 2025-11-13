import cv2
import numpy as np
from PIL import ImageFont, ImageDraw, Image    # 載入PIL函式庫來使用中文字型

def english_text():
    """
    cv2.putText(img, text, org, fontFace, fontScale, color, thickness, lineType)
    text: 文字內容
    org: 文字座標 (垂直方向是文字底部到影像頂端的距離)
    fontFace: 文字字型
    fontScale: 文字尺寸
    color: 線條顏色，使用 BGR
    thickness: 文字外框線條粗細，預設 1
    lineType: 外框線條樣式，預設 cv2.LINE_8，設定 cv2.LINE_AA 可以反鋸齒
    """
    img = np.zeros((150,500,3), dtype='uint8') # 建立 500x150 的黑色畫布
    text = 'Chiikawa!'
    org = (20,90)
    fontFace = cv2.FONT_HERSHEY_SIMPLEX
    fontScale = 2.5
    color = (255,150,0)
    thickness = 5
    lineType = cv2.LINE_AA
    cv2.putText(img, text, org, fontFace, fontScale, color, thickness, lineType)
    cv2.imshow("chiikawa", img)
    cv2.waitKey(0)      
    cv2.destroyAllWindows()

def chinese_text():
    img = np.zeros((150,450,3), dtype='uint8') # 繪製黑色畫布，圖像使用 NumPy 的陣列格式
                                               # 150為高，450為寬，3為通道數即BGR
    fontpath = "/System/Library/Fonts/PingFang.ttc" # 設定字型路徑
    font = ImageFont.truetype(fontpath, 50) # 設定字型與文字大小
    imgPil = Image.fromarray(img) # 將 img 轉換成 PIL 影像
    draw = ImageDraw.Draw(imgPil) # 畫畫
    draw.text((0, 0), '東京迪士尼樂園\n 上海迪士尼樂園', fill=(255, 255, 255), font=font) # 畫入文字
    img = np.array(imgPil) # 將 PIL 影像轉換成 numpy 陣列
    cv2.imshow("Disney Land", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    english_text()
    chinese_text()