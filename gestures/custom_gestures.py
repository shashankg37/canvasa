from enum import Enum


class Gesture(Enum):
    NONE = "None"
    DRAW = "Draw"
    ERASE = "Erase"
    CLEAR = "Clear"
    PINCH = "Pinch"
    MENU = "Menu"


class CustomGestureRecognizer:

    THUMB_TIP = 4

    INDEX_TIP = 8
    INDEX_PIP = 6

    MIDDLE_TIP = 12
    MIDDLE_PIP = 10

    RING_TIP = 16
    RING_PIP = 14

    PINKY_TIP = 20
    PINKY_PIP = 18

    def __init__(self):
        pass

    def finger_up(self, tip, pip, landmarks):

        return landmarks[tip].y < landmarks[pip].y

    def recognize(self, landmarks):

        if landmarks is None:
            return Gesture.NONE

        index = self.finger_up(
            self.INDEX_TIP,
            self.INDEX_PIP,
            landmarks,
        )

        middle = self.finger_up(
            self.MIDDLE_TIP,
            self.MIDDLE_PIP,
            landmarks,
        )

        ring = self.finger_up(
            self.RING_TIP,
            self.RING_PIP,
            landmarks,
        )

        pinky = self.finger_up(
            self.PINKY_TIP,
            self.PINKY_PIP,
            landmarks,
        )

        # Draw
        if index and not middle and not ring and not pinky:
            return Gesture.DRAW

        # Erase
        if index and middle and ring and pinky:
            return Gesture.ERASE

        # Clear
        if index and middle and not ring and not pinky:
            return Gesture.CLEAR

        return Gesture.NONE