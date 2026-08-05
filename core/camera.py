"""
camera.py

Handles webcam initialization, frame capture, and cleanup.
"""

import cv2

from config import (
    CAMERA_INDEX,
    FRAME_HEIGHT,
    FRAME_WIDTH,
    MIRROR_CAMERA,
)


class Camera:
    """
    Camera wrapper around OpenCV VideoCapture.
    """

    def __init__(self):
        self.cap = cv2.VideoCapture(CAMERA_INDEX,cv2.CAP_DSHOW)


        if not self.cap.isOpened():
            raise RuntimeError("Unable to open webcam.")

        # Set desired resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    def read(self):
        """
        Read a single frame from the webcam.

        Returns
        -------
        success : bool
            True if frame was captured successfully.
        frame : numpy.ndarray | None
            Captured frame.
        """

        success, frame = self.cap.read()

        if not success:
            return False, None

        if MIRROR_CAMERA:
            frame = cv2.flip(frame, 1)

        return True, frame

    def release(self):
        """
        Release camera resources.
        """

        if self.cap.isOpened():
            self.cap.release()