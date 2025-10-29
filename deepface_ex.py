import cv2
from deepface import DeepFace

# --- 配置 ---
# 設置您的臉部資料庫路徑
DB_PATH = "database" 

# 設置使用的模型和距離度量 (Cosine 適合 FaceNet 等模型)
# VGG-Face, FaceNet, OpenFace, DeepID, ArcFace, Dlib
MODEL_NAME = "VGG-Face"
DISTANCE_METRIC = "cosine"

# 設置偵測器：'opencv', 'ssd', 'dlib', 'mtcnn', 'retinaface', 'mediapipe', 'yolov8'
# 'opencv' 最快但準度較低；'retinaface' 或 'mtcnn' 準度高但較慢。
DETECTOR_BACKEND = "opencv" 

# --- 啟動實時辨識 ---

# DeepFace.find() 執行辨識的核心功能，但 DeepFace.stream() 
# 提供了更簡單的即時攝像頭介面。
print(f"正在啟動實時辨識 (使用模型: {MODEL_NAME}, 偵測器: {DETECTOR_BACKEND})...")
print("請確保 'database' 資料夾已備妥您的臉部照片。")
print("按下 'q' 鍵退出。")

try:
    # 呼叫 stream 函式，它會處理相機開啟和實時辨識的邏輯
    # 它會開啟一個 CV2 視窗，並在辨識出的人臉上標註名字
    DeepFace.stream(
        db_path = DB_PATH,
        model_name = MODEL_NAME,
        detector_backend = DETECTOR_BACKEND,
        distance_metric = DISTANCE_METRIC,
        # enable_face_prints = True # 啟用臉部特徵提取和比對
    )

except Exception as e:
    print(f"運行實時串流時發生錯誤: {e}")
    # 清理所有 OpenCV 視窗
    cv2.destroyAllWindows()

# 備註：DeepFace.stream() 內部會處理 cv2.VideoCapture 和 cv2.destroyAllWindows
# 如果運行失敗，則使用 finally 或 except 中的 destroyAllWindows 確保關閉。