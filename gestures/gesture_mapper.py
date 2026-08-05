"""
gesture_mapper.py

Maps MediaPipe gesture names to application actions.
"""

from enum import Enum


class Action(Enum):
    NONE = "NONE"

    DRAW = "DRAW"

    ERASE = "ERASE"

    PAUSE = "PAUSE"

    CLEAR = "CLEAR"

    SAVE = "SAVE"

    CHANGE_COLOR = "CHANGE_COLOR"


class GestureMapper:

    def __init__(self):

        self.mapping = {

            "Pointing_Up": Action.DRAW,

            "Open_Palm": Action.ERASE,

            "Closed_Fist": Action.PAUSE,

            "Victory": Action.CLEAR,

            "Thumb_Up": Action.SAVE,

            "ILoveYou": Action.CHANGE_COLOR,

            None: Action.NONE,
            "None": Action.NONE,
        }

    def get_action(self, gesture_name):

        return self.mapping.get(
            gesture_name,
            Action.NONE,
        )