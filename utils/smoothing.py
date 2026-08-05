"""
smoothing.py

Exponential Moving Average (EMA) smoother.
"""


class PointSmoother:
    """
    Smooth fingertip coordinates using
    Exponential Moving Average (EMA).
    """

    def __init__(self, alpha=0.25):

        self.alpha = alpha

        self.smoothed_point = None

    def reset(self):

        self.smoothed_point = None

    def smooth(self, point):

        if point is None:
            return None

        if self.smoothed_point is None:

            self.smoothed_point = point

            return point

        x = int(
            self.alpha * point[0]
            + (1 - self.alpha) * self.smoothed_point[0]
        )

        y = int(
            self.alpha * point[1]
            + (1 - self.alpha) * self.smoothed_point[1]
        )

        self.smoothed_point = (x, y)

        return self.smoothed_point