"""
coordinates.py

Utility functions for coordinate conversion.
"""



def normalized_to_pixel(
    x: float,
    y: float,
    width: int,
    height: int,
) -> tuple[int, int]:
    """
    Convert normalized MediaPipe coordinates
    to pixel coordinates.

    Parameters
    ----------
    x : float
        Normalized x coordinate (0.0 - 1.0)

    y : float
        Normalized y coordinate (0.0 - 1.0)

    width : int
        Frame width

    height : int
        Frame height

    Returns
    -------
    tuple[int, int]
        Pixel coordinates
    """

    pixel_x = int(x * width)
    pixel_y = int(y * height)

    return pixel_x, pixel_y


def landmark_to_pixel(
    landmark,
    width: int,
    height: int,
) -> tuple[int, int]:
    """
    Convert a MediaPipe landmark directly
    into pixel coordinates.
    """

    return normalized_to_pixel(
        landmark.x,
        landmark.y,
        width,
        height,
    )