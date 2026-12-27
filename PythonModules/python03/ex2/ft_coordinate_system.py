import math

def get_player_pos() -> tuple:
    passing = True
    coo = ()
    while passing:
        try:
            coo = tuple(map(int, input(f"Please enter x y z coordinates: ").split()))
            if len(coo) == 3:
                passing = False
            else:
                raise ValueError
        except Exception:
            print(f"Something went wrong. Please try again. "
                "Enter the coordinates separated by a space.")
    return (coo)

if __name__ == "__main__":
    print(f"{get_player_pos()}")
