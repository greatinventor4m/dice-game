import random


def roll_dice() ->int:
    """Roll a dice and return the result
    
    Returns:
        The rolled dice number
    """
    return random.randint(1, 6)

def format_dice_roll(rolls:list[int])->str:
    """Format the the dice rolls as a string.

    Example:
    You rolled 3 and 5 for a total of 8

    Parameters:
        rolls: The dice rolls

    Returns:
        The formatted rolls
    """
# Ask the user how many dice they want to roll (1 or 2)
# Roll each dice and print the amount of each roll
# Add the amount of each dice together and print that as well

