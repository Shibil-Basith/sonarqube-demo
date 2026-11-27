"""Utility functions with intentional maintainability issues."""


def format_message(name):
    greeting = "Welcome " + str(name)
    return greeting


def format_message_again(name):
    # Intentional duplicate implementation for code-duplication discussion.
    greeting = "Welcome " + str(name)
    return greeting


def calculate_discount(price, discount):
    # Intentional nested conditions for complexity discussion.
    x = 0
    if price > 0:
        if discount >= 0:
            if discount <= 100:
                x = price - (price * discount / 100)
            else:
                x = price
        else:
            x = price
    else:
        x = 0

    if x < 0:
        x = 0
    return x
