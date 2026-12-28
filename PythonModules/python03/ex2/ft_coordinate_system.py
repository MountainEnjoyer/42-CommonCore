import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            x, y, z = input("Please enter x y z coordinates: ").split()
            return (float(x), float(y), float(z))
        except ValueError:
            print("Something went wrong. Please try again. "
                  "Enter the coordinates separated by a space.")


if __name__ == "__main__":
    pos = get_player_pos()
    print(f"Player position: {pos}")
    print(f"X : {pos[0]}")
    print(f"Y : {pos[1]}")
    print(f"Z : {pos[2]}")
    dist = math.sqrt(pos[0]**2 + pos[1]**2 + pos[2]**2)
    print(f"Distance from the center (0,0,0): {dist}")
    pos2 = get_player_pos()
    print(f"Player2 position: {pos2}")
    print(f"X : {pos2[0]}")
    print(f"Y : {pos2[1]}")
    print(f"Z : {pos2[2]}")
    dist2 = math.sqrt((pos[0] - pos2[0])**2
                      + (pos[1] - pos2[1])**2
                      + (pos[2] - pos2[2])**2)
    print(f"Distance between the two players [{pos} {pos2}]: {dist2}")
