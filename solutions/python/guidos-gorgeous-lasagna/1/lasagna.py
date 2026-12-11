
"""Functions used in preparing Guido's gorgeous lasagna."""

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


def bake_time_remaining(elapsed_bake_time):
    """Calculate the remaining bake time.

    Parameters:
        elapsed_bake_time (int): Baking time already elapsed.

    Returns:
        int: Remaining baking time in minutes.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """Calculate preparation time based on the number of layers.

    Parameters:
        number_of_layers (int): Number of lasagna layers.

    Returns:
        int: Total preparation time in minutes.
    """
    return number_of_layers * PREPARATION_TIME


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate total elapsed preparation and baking time.

    Parameters:
        number_of_layers (int): Number of lasagna layers.
        elapsed_bake_time (int): Baking time already elapsed.

    Returns:
        int: Total elapsed time in minutes.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time

