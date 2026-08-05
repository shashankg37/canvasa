"""
app.py

Main application entry point.
"""

import time

import cv2

from config import (
    COLORS,
    KEY_CLEAR,
    KEY_QUIT,
    KEY_SAVE,
    SHOW_FPS,
    
)
from core.camera import Camera
from core.canvas import Canvas
from core.gesture_tracker import GestureTracker
from core.hand_tracker import HandTracker
from core.renderer import Renderer
from gestures.gesture_mapper import (
    Action,
    GestureMapper,
)
from utils.coordinates import landmark_to_pixel
from utils.smoothing import PointSmoother

INDEX_FINGER_TIP = 8


def main():

    camera = Camera()

    hand_tracker = HandTracker()

    gesture_tracker = GestureTracker()

    renderer = Renderer()

    canvas = Canvas()

    gesture_mapper = GestureMapper()

    smoother = PointSmoother()

    color_names = list(COLORS.keys())

    color_index = 0

    canvas.set_brush_color(
        COLORS[color_names[color_index]]
    )

    previous_action = Action.NONE

    previous_time = time.perf_counter()

    while True:

        success, frame = camera.read()

        if not success:
            break

        timestamp_ms = int(
            time.perf_counter() * 1000
        )

        hand_result = hand_tracker.detect(
            frame,
            timestamp_ms,
        )

        gesture_result = gesture_tracker.recognize(
            frame,
            timestamp_ms,
        )

        gesture_name = None

        if (
            gesture_result.gestures
            and len(gesture_result.gestures) > 0
            and len(gesture_result.gestures[0]) > 0
        ):

            gesture_name = (
                gesture_result.gestures[0][0].category_name
            )

        action = gesture_mapper.get_action(
            gesture_name
        )

        point = None

        if hand_result.hand_landmarks:

            landmark = hand_result.hand_landmarks[0][
                INDEX_FINGER_TIP
            ]

            height, width = frame.shape[:2]

            point = landmark_to_pixel(
                landmark,
                width,
                height,
            )

            point = smoother.smooth(
                point
            )
            cv2.circle(
                frame,
                point,
                canvas.brush_size,
                canvas.brush_color,
                2,
                )

        else:

            smoother.reset()

            canvas.start_stroke()

        if action == Action.DRAW and point is not None:

            canvas.draw(point)

        elif action == Action.ERASE:

            canvas.erase(point)

        elif action == Action.PAUSE:

            canvas.start_stroke()

        elif action == Action.CLEAR:

            if previous_action != Action.CLEAR:
                canvas.clear()

            canvas.start_stroke()

        elif action == Action.SAVE:

            if previous_action != Action.SAVE:
                canvas.save()

        elif action == Action.CHANGE_COLOR:  # noqa: SIM102

            if previous_action != Action.CHANGE_COLOR:

                color_index = (
                    color_index + 1
                ) % len(color_names)

                canvas.set_brush_color(
                    COLORS[color_names[color_index]]
                )

        previous_action = action

        frame = renderer.draw_landmarks(
            frame,
            hand_result,
        )

        frame = renderer.draw_handedness(
            frame,
            hand_result,
        )

        frame = renderer.draw_gesture(
            frame,
            gesture_name if gesture_name else "None",
        )

        frame = canvas.overlay(frame)

        if SHOW_FPS:

            current_time = time.perf_counter()

            fps = 1.0 / (
                current_time - previous_time
            )

            previous_time = current_time

            frame = renderer.draw_fps(
                frame,
                fps,
            )

        cv2.imshow(
            "Gesture Drawing",
            frame,
        )

        key = cv2.waitKey(1) & 0xFF

        if key == KEY_QUIT:

            break

        elif key == KEY_CLEAR:

            canvas.clear()

        elif key == KEY_SAVE:

            canvas.save()

        elif key == ord("+"):

            canvas.increase_brush()

        elif key == ord("-"):

            canvas.decrease_brush()

    hand_tracker.close()

    gesture_tracker.close()

    camera.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":

    main()