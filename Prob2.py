from manifest import MANIFEST


def is_seat_available(seat, full_manifest):
    """Predicate function to determine if a seat is available.

    Args:
        seat (str): The seat number and letter to check
        full_manifest (list): The full passenger manifest

    Returns:
        (bool): Whether the target seat is currently unoccupied
    """


def avg_age_window_seats(full_manifest):
    """Computes the average age of all individuals in a window seat.

    Args:
        full_manifest (list):The full passenger manifest

    Returns:
        (float): The average age
    """


def test_is_seat_available():
    """Some checks for the is_seat_available function"""
    assert not is_seat_available("24A", MANIFEST)
    assert not is_seat_available("8F", MANIFEST)
    assert is_seat_available("22D", MANIFEST)
    assert is_seat_available("16E", MANIFEST)


if __name__ == "__main__":
    print(is_seat_available("1A", MANIFEST))
