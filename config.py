
from pathlib import Path

import cv2

# Project Paths

PROJECT_ROOT = Path(__file__).resolve().parent

MODELS_DIR = PROJECT_ROOT / "models"

HAND_LANDMARKER_MODEL = MODELS_DIR / "hand_landmarker.task"
GESTURE_RECOGNIZER_MODEL = MODELS_DIR / "gesture_recognizer.task"


# Camera Settings

CAMERA_INDEX = 0

FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

WINDOW_NAME = "Gesture Drawing"

SHOW_FPS = True
MIRROR_CAMERA = True



# MediaPipe Settings


NUM_HANDS = 2

MIN_HAND_DETECTION_CONFIDENCE = 0.5

MIN_HAND_PRESENCE_CONFIDENCE = 0.5

MIN_TRACKING_CONFIDENCE = 0.5


# Gesture Recognition

GESTURE_SCORE_THRESHOLD = 0.5


# Drawing Settings

COLORS = {
    "RED": (0, 0, 255),
    "GREEN": (0, 255, 0),
    "BLUE": (255, 0, 0),
    "YELLOW": (0, 255, 255),
    "PURPLE": (255, 0, 255),
    "WHITE": (255, 255, 255),
    "BLACK": (0, 0, 0),
}      # Magenta (BGR)
BRUSH_COLOR = COLORS["PURPLE"]

ERASER_COLOR = (0, 0, 0)

MIN_BRUSH_SIZE = 1

MAX_BRUSH_SIZE = 30

DEFAULT_BRUSH_SIZE = 6

BRUSH_SIZE = DEFAULT_BRUSH_SIZE

ERASER_SIZE = 35

LINE_TYPE = 16 
LINE_TYPE = cv2.LINE_AA 


# Canvas

CANVAS_BACKGROUND = (0, 0, 0)

CANVAS_ALPHA = 0.65


# Landmark Drawing

LANDMARK_RADIUS = 5

LANDMARK_COLOR = (0, 255, 0)

CONNECTION_COLOR = (255, 255, 255)

CONNECTION_THICKNESS = 2


# UI

FONT_SCALE = 0.8

FONT_THICKNESS = 2

TEXT_COLOR = (255, 255, 255)

FPS_COLOR = (0, 255, 0)

GESTURE_COLOR = (0, 255, 255)


# Smoothing

SMOOTHING_WINDOW = 12


# Keyboard Shortcuts

KEY_QUIT = ord("q")

KEY_CLEAR = ord("c")

KEY_SAVE = ord("s")


# Output

OUTPUT_DIR = PROJECT_ROOT / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

SAVE_FILENAME = "drawing.png"

