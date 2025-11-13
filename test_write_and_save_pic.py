import cv2 # 匯入 OpenCV 函式庫
import numpy as np

def basic_picture(image):
    """
    imwrite() 有三個參數
    第一個參數為檔案的路徑和名稱
    第二個參數為要寫入的資料內容
    第三個參數為圖片壓縮品質的設定
    """
    cv2.imwrite('rainbow.png', image, [cv2.IMWRITE_JPEG_QUALITY, 80]) # 存檔為壓縮品質 80 的 png
    cv2.imwrite('colors.jpg', image) # 將處理好的資料內容寫入並儲存為圖片

def arr_make_pic(): # 儲存陣列產生的圖片
    image = np.zeros((500,500,3), dtype='uint8') # 快速產生 500x500，每個項目為 [0,0,0] 的三維陣列
    image[150:350, 150:350] = [0,0,255] # 將中間 200x200 的每個項目內容，改為 [0,0,255]
    cv2.imwrite('red.jpg', image) # 存成 red.jpg
    cv2.imshow('red', image) 
    cv2.waitKey(0)                 
    cv2.destroyAllWindows()

if __name__ == '__main__':   
    img = cv2.imread('rainbow.jpg', cv2.IMREAD_GRAYSCALE) # 以灰階模式開啟圖片
        
    basic_picture(img)
    arr_make_pic()

    
