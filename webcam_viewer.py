import cv2

# 1. 建立 VideoCapture 物件
# 參數 0 通常代表系統中的第一個攝影機（筆電內建攝影機）
# 如果你有外接攝影機，可能需要嘗試 1, 2, ...
cap = cv2.VideoCapture(0)

# 檢查攝影機是否成功開啟
if not cap.isOpened():
    print("錯誤：無法開啟攝影機。請檢查攝影機索引是否正確。")
    exit()

print("攝影機已開啟，按下 'q' 鍵退出。")

while True:
    # 2. 讀取影格 (Frame)
    # ret: 布林值，表示是否成功讀取影格
    # frame: 實際的影像影格（NumPy 陣列）
    ret, frame = cap.read()

    # 如果無法讀取影格，則退出迴圈
    if not ret:
        print("無法接收影格 (串流結束?)。退出 ...")
        break

    # 3. 顯示影像
    # 'Live Camera Feed' 是顯示視窗的名稱
    cv2.imshow('Live Camera Feed', frame)

    # 4. 檢查按鍵事件
    # cv2.waitKey(1) 等待 1 毫秒
    # 檢查按下的鍵是否為 'q' (ASCII 值)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 5. 釋放資源並關閉視窗
cap.release()
cv2.destroyAllWindows()

print("程式已結束。")