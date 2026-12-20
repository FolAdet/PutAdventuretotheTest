#Create an adventure game sim
#first lets display the title of the sim
print("=======================================================================")
print("                         Let the Adventure Begin                       ")
print("=======================================================================")

print("Introduction: THE LAST SIGNAL")
print("")
print("You wake up to the sound of an alarm.")
print("")
print("A dim red light flashes above your head. Your ears are ringing, your vision is blurry, and your body feels as though it has been asleep for weeks.")
print("")
print("You are lying on the cold metal floor of a medical examination room aboard the Astra-9, an advanced research station orbiting an uncharted planet.")
print("")
print("")
print("You slowly get up and notice three things:")
print("-The station's emergency power is failing.")
print("-The crew's whereabouts are unknown.")
print("-Something is moving inside the ventilation system.")
print("")
print("")
print("")
print("")
print("You approach the medical terminal. Its screen flickers before displaying an automated emergency report:")
print("")
#user will have to press enter to continue
input("Press Enter to continue....")
print("")
print("")
print("ASTRA-9 EMERGENCY REPORT")
print("OXYGEN LEVEL: 68%")
print("-Estimated breathable oxygen remaining: 45 minutes.")
print("")
print("POWER: 23%")
print("-Multiple station systems offline.")
print("")
print("CREW STATUS: UNKNOWN")
print("-No active life signs detected.")
print("")
print("UNIDENTIFIED MOVEMENT: DETECTED")
print("-Ventilation network, Decks 2–5.")
print("")
print("Automated message: 'If you can hear this, do not attempt to access the lower ventilation network.'")
print("")
print("You have no memory of what happened before waking up.")
print("")
print("A second message appears on the screen:")
print("")
print("'COMMANDER, IF YOU ARE AWAKE, DO NOT TRUST THE CREW MANIFEST.'")
print("Before you can investigate, the terminal shuts down.")
print("")
print("You are alone.")
print("Or at least, you think you are.")
print("")
#user will have to press enter to continue
input("Press Enter to continue....")

#game directions
print("Directions and gameplay rules")
print("Your decisions will determine whether you survive, discover the truth, and escape the station.")
print("")
print("There are 10 scenarios. Each scenario presents three choices. Every choice has consequences that affect your survival and the final outcome.")
print("")
print("Your main objectives:")
print("-Explore the station and discover what happened to the crew.")
print("-Collect useful equipment, including keycards, weapons, and oxygen supplies.")
print("-Avoid or confront the unknown creature.")
print("-Restore the station's power and life-support systems if possible.")
print("-Decide whether to repair the station or escape.")
print("")

#player stats
print("Player statistics")
print("Start the adventure with the following statistics:")
print("Statistic")
print("Oxygen: 100")
print("Health: 100")
print("Power: 50")
print("Survival points: 0")
print("Time remaining: 45 minutes")
print("Oxygen is represented as a survival resource from 100 to 0. It decreases as time passes.")

#point system
print("_" * 80)
print("""
Point system
Each decision affects your survival score.
- +10 points
   Excellent decision: improves your chances of survival.
- +5 points
   Good decision: provides a useful advantage.
- 0 points
   Neutral decision: neither helps nor hurts significantly.
- -5 points
   Poor decision: creates additional problems.
- -10 points
   Dangerous decision: puts your survival at risk.
""")

print("_" * 80)
print("""
Time passed	Oxygen lost
1 minute	2 points
2 minutes	4 points
3 minutes	6 points
5 minutes	10 points
""")

#rules for the adventure
print("""Important rules:
- If oxygen reaches zero, you die.
- If health reaches zero, you die.
- Certain keycards and items unlock special choices later.
- Some decisions have consequences that only become apparent several scenarios later.
- Your final ending depends on your score, inventory, and decisions.
Inventory
You begin with:
- Emergency flashlight
- Damaged communication device
- Basic medical kit (one use)
You can collect additional items throughout the adventure.
""")

#player inventory
print("""
Inventory
You begin with:
- Emergency flashlight
- Damaged communication device
- Basic medical kit (one use)
You can collect additional items throughout the adventure.
""")


#scenerio one
print("-"*80)
print("""
Scenario 1: The Medical Bay

You step away from the medical terminal and examine the room.

A cabinet is hanging open. Medical supplies are scattered across the floor. You notice a dead security officer near the entrance. His uniform is torn, and there are deep scratches across the metal wall beside him.

You approach the body and notice a security keycard attached to his belt.

Suddenly, something bangs against the ventilation shaft above you.

What do you do?
A 
Choice A: Search the medical cabinets for supplies.

B 
Choice B: Immediately leave the medical bay.

C 
Choice C: Open the ventilation shaft and investigate the noise.
""")