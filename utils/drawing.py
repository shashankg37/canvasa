"""
drawing.py

Reusable OpenCV drawing utilities.
"""

import cv2

from config import (
    FONT_SCALE,
    FONT_THICKNESS,
    TEXT_COLOR,
)


def draw_text(
    frame,
    text,
    position,
    color=TEXT_COLOR,
    scale=FONT_SCALE,
    thickness=FONT_THICKNESS,
):
    """
    Draw text on a frame.
    """

    cv2.putText(
        frame,
        text,
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        color,
        thickness,
        cv2.LINE_AA,
    )


def draw_circle(
    frame,
    center,
    radius,
    color,
    thickness=-1,
):
    """
    Draw a circle.
    """

    cv2.circle(
        frame,
        center,
        radius,
        color,
        thickness,
        cv2.LINE_AA,
    )


def draw_line(
    frame,
    start,
    end,
    color,
    thickness=2,
):
    """
    Draw a line.
    """

    cv2.line(
        frame,
        start,
        end,
        color,
        thickness,
        cv2.LINE_AA,
    )


def draw_rectangle(
    frame,
    top_left,
    bottom_right,
    color,
    thickness=2,
):
    """
    Draw a rectangle.
    """

    cv2.rectangle(
        frame,
        top_left,
        bottom_right,
        color,
        thickness,
    )


def draw_filled_rectangle(
    frame,
    top_left,
    bottom_right,
    color,
):
    """
    Draw a filled rectangle.
    """

    cv2.rectangle(
        frame,
        top_left,
        bottom_right,
        color,
        -1,
    )


def draw_brush_preview(
    frame,
    position,
    radius,
    color,
):
    """
    Draw the current brush preview.
    """

    cv2.circle(
        frame,
        position,
        radius,
        color,
        -1,
        cv2.LINE_AA,
    )


def draw_crosshair(
    frame,
    center,
    size=10,
    color=(255, 255, 255),
):
    """
    Draw a crosshair.
    """

    x, y = center

    cv2.line(
        frame,
        (x - size, y),
        (x + size, y),
        color,
        2,
    )

    cv2.line(
        frame,
        (x, y - size),
        (x, y + size),
        color,
        2,
    )