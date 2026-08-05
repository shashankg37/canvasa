"""
brush_engine.py

Texture-based brush rendering engine.
"""

from pathlib import Path

import cv2
import numpy as np


class BrushEngine:

    def __init__(
        self,
        brushes_dir: Path,
        brush_name: str = "pencil",
    ):

        self.brushes_dir = Path(brushes_dir)

        self.brush = None

        self.brush_name = None

        self.set_brush(brush_name)

    def set_brush(
        self,
        brush_name: str,
    ):

        brush_path = (
            self.brushes_dir /
            f"{brush_name}.png"
        )

        brush = cv2.imread(
            str(brush_path),
            cv2.IMREAD_UNCHANGED,
        )

        if brush is None:
            raise FileNotFoundError(
                f"Brush not found: {brush_path}"
            )

        if brush.shape[2] == 3:

            alpha = np.full(
                brush.shape[:2],
                255,
                dtype=np.uint8,
            )

            brush = np.dstack(
                (brush, alpha)
            )

        self.brush = brush

        self.brush_name = brush_name

    def stamp(
        self,
        canvas,
        point,
        size,
    ):

        if point is None:
            return

        brush = cv2.resize(
            self.brush,
            (
                size * 2,
                size * 2,
            ),
            interpolation=cv2.INTER_AREA,
        )

        h, w = brush.shape[:2]

        x = point[0] - w // 2
        y = point[1] - h // 2

        if (
            x < 0
            or y < 0
            or x + w > canvas.shape[1]
            or y + h > canvas.shape[0]
        ):
            return

        roi = canvas[
            y:y + h,
            x:x + w,
        ]

        alpha = (
            brush[:, :, 3] / 255.0
        )[:, :, np.newaxis]

        brush_rgb = brush[:, :, :3]

        roi[:] = (
            alpha * brush_rgb
            + (1 - alpha) * roi
        ).astype(np.uint8)