"""
canvas.py

Canvas management using texture brushes.
"""

from pathlib import Path

import cv2
import numpy as np

from config import (
    BRUSH_COLOR,
    DEFAULT_BRUSH_SIZE,
    CANVAS_ALPHA,
    ERASER_SIZE,
    FRAME_HEIGHT,
    FRAME_WIDTH,
    OUTPUT_DIR,
    SAVE_FILENAME,
    PROJECT_ROOT,
)

from core.brush_engine import BrushEngine


class Canvas:

    def __init__(self):

        self.canvas = np.zeros(
            (FRAME_HEIGHT, FRAME_WIDTH, 3),
            dtype=np.uint8,
        )

        self.brush_color = BRUSH_COLOR

        self.brush_size = DEFAULT_BRUSH_SIZE

        self.eraser_size = ERASER_SIZE

        self.previous_point = None

        self.brush_engine = BrushEngine(
            PROJECT_ROOT / "assets" / "brushes",
            "pencil",
        )

    def start_stroke(self):

        self.previous_point = None

    def draw(self, point):

        if point is None:
            return

        if self.previous_point is None:

            self.previous_point = point

            self.brush_engine.stamp(
                self.canvas,
                point,
                self.brush_size,
            )

            return

        dx = point[0] - self.previous_point[0]
        dy = point[1] - self.previous_point[1]

        distance = max(
            abs(dx),
            abs(dy),
        )

        if distance == 0:

            self.brush_engine.stamp(
                self.canvas,
                point,
                self.brush_size,
            )

            return

        for i in range(distance):

            x = int(
                self.previous_point[0]
                + dx * i / distance
            )

            y = int(
                self.previous_point[1]
                + dy * i / distance
            )

            self.brush_engine.stamp(
                self.canvas,
                (x, y),
                self.brush_size,
            )

        self.previous_point = point

    def erase(self, point):

        if point is None:
            return

        cv2.circle(
            self.canvas,
            point,
            self.eraser_size,
            (0, 0, 0),
            -1,
        )

    def clear(self):

        self.canvas[:] = 0

    def overlay(self, frame):

        return cv2.addWeighted(
            frame,
            1.0,
            self.canvas,
            CANVAS_ALPHA,
            0,
        )

    def set_brush(self, name):

        self.brush_engine.set_brush(name)

    def set_brush_color(self, color):

        self.brush_color = color

    def set_brush_size(self, size):

        self.brush_size = size

    def increase_brush(self):

        self.brush_size = min(
            30,
            self.brush_size + 1,
        )

    def decrease_brush(self):

        self.brush_size = max(
            1,
            self.brush_size - 1,
        )

    def save(self, filename=SAVE_FILENAME):

        output_path = Path(OUTPUT_DIR) / filename

        cv2.imwrite(
            str(output_path),
            self.canvas,
        )

        return output_path