import sys

if __name__ == "__main__":
    arg = []
    if (len(sys.argv) > 1):
        for i in sys.argv[1:]:
            try:
                arg.append(int(i))
            except ValueError:
                print(f"Invalid Parameter: '{i}'")
        if not arg:
            print("No score provided. Usage: python3 "
                  "ft_score_anylitcs.py <score1> <score2> ...")
        else:
            print(f"Total Players: {len(arg)}")
            print(f"Total Score: {sum(arg)}")
            print(f"Average Score: {sum(arg)/len(arg)}")
            print(f"High Score: {max(arg)}")
            print(f"Low Score: {min(arg)}")
            print(f"Range: {max(arg) - min(arg)}")

    else:
        print("No score provided. Usage: python3 "
              "ft_score_anylitcs.py <score1> <score2> ...")
