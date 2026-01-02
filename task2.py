import turtle

# configuration
RECURSION_LEVEL = 4
SNOWFLAKE_SIZE = 500

def koch_curve(t, length, level):
    """
    Draws a Koch curve recursively.

    Parameters:
        t(turtle.Turtle): Turtle object for drawing
        length(float): Length of the line segment
        level(int): Current recursion level

    Returns:
        None
    """
    if level == 0:
        # base case: draw a straight line
        t.forward(length)
    else:
        # recursive case: divide line into 4 segments
        new_length = length / 3
        
        koch_curve(t, new_length, level - 1)  # first segment
        t.left(60)                             # turn left 60°
        koch_curve(t, new_length, level - 1)  # second segment (up)
        t.right(120)                           # turn right 120°
        koch_curve(t, new_length, level - 1)  # third segment (down)
        t.left(60)                             # turn left 60°
        koch_curve(t, new_length, level - 1)  # fourth segment


def koch_snowflake(t, size, level):
    """
    Draws a complete Koch snowflake (3 Koch curves forming a triangle).

    Parameters:
        t(turtle.Turtle): Turtle object for drawing
        size(float): Size of the snowflake
        level(int): Recursion level

    Returns:
        None
    """
    for _ in range(3):
        koch_curve(t, size, level)
        t.right(120)  # turn to draw next side of triangle


def main():
    """
    Main function that sets up turtle and draws the Koch snowflake.
    """
    # setup screen
    screen = turtle.Screen()
    screen.title(f"Koch Snowflake - Recursion Level: {RECURSION_LEVEL}")
    screen.bgcolor("white")
    
    # setup turtle
    t = turtle.Turtle()
    t.speed(0)  # fastest speed
    t.color("blue")
    t.pensize(1)
    
    # position turtle to center the snowflake
    t.penup()
    t.goto(-SNOWFLAKE_SIZE / 2, SNOWFLAKE_SIZE / 3)
    t.pendown()
    
    print("=" * 50)
    print("Koch Snowflake Fractal")
    print("=" * 50)
    print(f"Recursion level: {RECURSION_LEVEL}")
    print(f"Snowflake size: {SNOWFLAKE_SIZE}")
    print("-" * 50)
    print("Drawing...")
    
    # draw snowflake
    koch_snowflake(t, SNOWFLAKE_SIZE, RECURSION_LEVEL)
    
    print("Done! Click on the window to close.")
    print("=" * 50)
    
    # hide turtle and wait for click to close
    t.hideturtle()
    screen.exitonclick()


if __name__ == "__main__":
    main()
