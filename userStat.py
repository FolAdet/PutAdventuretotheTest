#starting adventurere stats
keycard = False
ammunition = False
electricalTool = False

#function that diplays current stat of the adventurer
def display_statistics(health, oxygen, power, survivalPoints, timeRemaining):
    print(f"Health: {health}")
    #give warning at low health stages
    if health < 25:
        print("WARNING: Low Health at 25%")
    elif health > 80:
        print("Health is optimal")
    print(f"Oxygen: {oxygen}")
    print(f"Power: {power}")
    print(f"Survival Points: {survivalPoints}")
    print(f'Time Remaining: {timeRemaining}')