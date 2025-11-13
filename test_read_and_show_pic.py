import cv2 # 匯入 OpenCV 函式庫

def basic_picture(image):
    cv2.imshow("window's name", image) # 賦予開啟的視窗名稱，開啟圖片，按下任意鍵停止
    cv2.waitKey(0) # 設定 0 表示不要主動關閉視窗，單位為毫秒，如2000為2秒後自動關閉視窗
    cv2.destroyAllWindows() # 結束所有圖片視窗

if __name__ == '__main__':
    """
    imread()有兩個參數，
    第一個參數為檔案的路徑和名稱，
    第二個參數可不填，表示以何種模式(mode)開啟圖片，預設使用 cv2.IMREAD_COLOR 模式
    開啟的圖片支援常見的 jpg、png 等格式
    """
    img = cv2.imread('sylveon.png') # 讀取圖片
    img = cv2.imread('sylveon.png', cv2.IMREAD_GRAYSCALE) # 以灰階模式開啟圖片，也可用數字代替，如灰階為2
    """
    1	cv2.IMREAD_UNCHANGED: 原本的圖像(如果圖像有 alpha 通道則會包含)
    2	cv2.IMREAD_GRAYSCALE: 灰階圖像
    3	cv2.IMREAD_COLOR: BGR 彩色圖像
    4	cv2.IMREAD_ANYDEPTH: 具有對應的深度時返回 16/32 位元圖像，否則將其轉換為 8 位元圖像
    5	cv2.IMREAD_ANYCOLOR: 以任何可能的顏色格式讀取圖像
    6	cv2.IMREAD_LOAD_GDAL: 使用 gdal 驅動程式加載圖像
    7	cv2.IMREAD_REDUCED_GRAYSCALE_2: 灰階圖像，圖像尺寸減小 1/2
    8	cv2.IMREAD_REDUCED_COLOR_2: BGR 彩色圖像，圖像尺寸減小 1/2
    9	cv2.IMREAD_REDUCED_GRAYSCALE_4: 灰階圖像，圖像尺寸縮小 1/4
    10	cv2.IMREAD_REDUCED_COLOR_4: BGR 彩色圖像，圖像尺寸減小 1/4
    11	cv2.IMREAD_REDUCED_GRAYSCALE_8: 灰階圖像，圖像尺寸縮小 1/8
    12	cv2.IMREAD_REDUCED_COLOR_8	BGR: 彩色圖像，圖像尺寸減小 1/8
    13	cv2.IMREAD_IGNORE_ORIENTATION: 不要根據 EXIF 資訊的方向標誌旋轉圖像
    """ 
    read_and_show = basic_picture(img)
