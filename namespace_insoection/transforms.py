"""Data unit and ratio transformation utilities."""


def to_mb(bytes_val: int | float) -> float:
    """Convert bytes to megabytes (binary MiB standard: 1024^2)."""
    return bytes_val / (1024 ** 2)


def to_gb(bytes_val: int | float) -> float:
    """Convert bytes to gigabytes (binary GiB standard: 1024^3)."""
    return bytes_val / (1024 ** 3)


def to_percentage(part: int | float, total: int | float) -> float:
    """Calculate percentage of part relative to total."""
    if total == 0:
        raise ValueError("Total cannot be zero when calculating percentage.")
    return (part / total) * 100.0


if __name__ == "__main__":
    # Sanity checks (only execute when running transforms.py directly)
    assert to_mb(1048576) == 1.0, "1 MiB should equal 1.0 MB"
    assert to_gb(1073741824) == 1.0, "1 GiB should equal 1.0 GB"
    assert to_percentage(4, 16) == 25.0, "4 of 16 should equal 25.0%"
    print("transforms.py sanity checks passed!")
