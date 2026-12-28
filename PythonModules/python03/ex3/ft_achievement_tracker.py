import random

def gen_player_achievements() -> set:
    achievements = [
        "First Steps",
        "Bug Squasher",
        "Night Owl",
        "Early Bird",
        "Marathon Runner",
        "Bookworm",
        "Zero Inbox",
        "Speedrunner",
        "Team Player",
        "Mentor",
        "Code Architect",
        "Streak Keeper",
        "Polyglot",
        "Summit Reached",
        "Perfectionist",
        "Explorer",
        "Comeback Kid",
        "Master Negotiator",
        "Lifelong Learner",
        "Hall of Famer",
    ]
    lenght = len(achievements)
    achi_num = int(random.randrange(int(lenght/3), lenght))
    player = set()
    for i in range(0, achi_num):
        active = set(achievements[0])
        player = player.union(active)
    return player

if __name__ == "__main__":
    print(gen_player_achievements())
