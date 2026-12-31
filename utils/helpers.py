"""Helper utility functions."""


def clamp(value, min_val, max_val):
    return max(min_val, min(value, max_val))


def lerp(a, b, t):
    return a + (b - a) * t


def lerp_color(c1, c2, t):
    """Linearly interpolate between two RGB tuples."""
    t = clamp(t, 0.0, 1.0)
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def format_ms(seconds: float) -> str:
    return f"{seconds * 1000:.2f} ms"