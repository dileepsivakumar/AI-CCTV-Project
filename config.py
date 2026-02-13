# config.py

# --- Camera and Video Settings ---
WEBCAM_INDEX = 0  # 0 for the default webcam
VIDEO_WIDTH = 640
VIDEO_HEIGHT = 480
FPS = 20.0

# --- Motion Detection Settings ---
# Try changing it to this
MOTION_THRESHOLD = 1000  # Area size to trigger motion detection
RECORD_COOLDOWN_SECONDS = 5.0 #How long to wait after motion stops before saving video

# --- File Paths ---
RECORDINGS_DIR = "recordings"
MODEL_PATH = "model/weapon_detector.tflite"
LOG_FILE = "logs/activity.log"