import cv2

from config import (
    CONNECTION_COLOR,
    CONNECTION_THICKNESS,
    FONT_SCALE,
    FONT_THICKNESS,
    FPS_COLOR,
    GESTURE_COLOR,
    LANDMARK_COLOR,
    LANDMARK_RADIUS,
    TEXT_COLOR,
)

HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (0, 17), (17, 18), (18, 19),
    (19, 20)
]

class Renderer:

    def __init__(self):
        self.font = cv2.FONT_HERSHEY_SIMPLEX

    def draw_landmarks(self, frame, result):
        """
        Draw landmarks and hand skeleton.
        """

        if not result.hand_landmarks:
            return frame

        height, width = frame.shape[:2]

        for hand in result.hand_landmarks:

            # Draw connections
            for connection in HAND_CONNECTIONS:

                start = hand[connection[0]]
                end = hand[connection[1]]

                x1 = int(start.x * width)
                y1 = int(start.y * height)

                x2 = int(end.x * width)
                y2 = int(end.y * height)

                cv2.line(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    CONNECTION_COLOR,
                    CONNECTION_THICKNESS,
                )

            # Draw landmarks
            for landmark in hand:

                x = int(landmark.x * width)
                y = int(landmark.y * height)

                cv2.circle(
                    frame,
                    (x, y),
                    LANDMARK_RADIUS,
                    LANDMARK_COLOR,
                    -1,
                )

        return frame

    def draw_handedness(self, frame, result):
        """
        Draw Left / Right label.
        """

        if not result.hand_landmarks:
            return frame

        height, width = frame.shape[:2]

        for hand, handedness in zip(
            result.hand_landmarks,
            result.handedness,
        ):

            wrist = hand[0]

            x = int(wrist.x * width)
            y = int(wrist.y * height) - 20

            label = handedness[0].category_name

            cv2.putText(
                frame,
                label,
                (x, y),
                self.font,
                FONT_SCALE,
                TEXT_COLOR,
                FONT_THICKNESS,
            )

        return frame

    def draw_gesture(self, frame, gesture):
        """
        Display current gesture.
        """

        cv2.putText(
            frame,
            f"Gesture: {gesture}",
            (20, 40),
            self.font,
            FONT_SCALE,
            GESTURE_COLOR,
            FONT_THICKNESS,
        )

        return frame

    def draw_fps(self, frame, fps):
        """
        Display FPS.
        """

        cv2.putText(
            frame,
            f"FPS: {int(fps)}",
            (20, 80),
            self.font,
            FONT_SCALE,
            FPS_COLOR,
            FONT_THICKNESS,
        )

        return frame