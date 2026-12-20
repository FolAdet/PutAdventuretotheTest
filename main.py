import random
import sys
from textwrap import dedent
import intro
from userChoice import user_choice
from userStat import display_statistics



health = 100
oxygen = 100
power = 50
survivalPoints = 0
timeRemaining = 45

# the point sys for the choices the user makes
exCh = 10
goCh = 5
nuCh = 0
poCh = -5
daCh = -10

# Inventory and progress flags
inv = []
keycard = ammunition = enePistol = False
eneAmmo = 0
creatureResearchData = engAccessCode = False
electricalTool = powerCell = False

def get_choice():
    """Collect and validate a fresh choice for each scenario."""
    while True:
        choice = str(user_choice()).strip().upper()
        if choice in ("A", "B", "C"):
            return choice
        print("Invalid choice. Enter A, B, or C.")

def show_stats():
    display_statistics(health, oxygen, power, survivalPoints, timeRemaining)


def scenario_1():
    global health, oxygen, power, survivalPoints, timeRemaining
    global keycard, ammunition, enePistol, eneAmmo
    global creatureResearchData, engAccessCode, electricalTool, powerCell

    print("-"*80)
    print(dedent("""
    Scenario 1: The Medical Bay

    You step away from the medical terminal and examine the room.

    A cabinet is hanging open. Medical supplies are scattered across the floor. You notice a dead security officer near the entrance. His uniform is torn, and there are deep scratches across the metal wall beside him.

    You approach the body and notice a security keycard attached to his belt.

    Suddenly, something bangs against the ventilation shaft above you.

    What do you do?
    Choice A: Search the medical cabinets for supplies.

    Choice B: Immediately leave the medical bay.

    Choice C: Open the ventilation shaft and investigate the noise.
    """))

    choice = get_choice()

    if choice == "A":
        survivalPoints += exCh
        timeRemaining -= 3
        oxygen -= 6
        print("you found 2 oxygen canisters and 1 medical injection")
        inv.append("oxygen canister")
        inv.append("oxygen canister")
        inv.append("medical injection")

    elif choice == "B":
        survivalPoints += nuCh
        timeRemaining -= 1
        oxygen -= 2
        print("You decide that staying in the room is too dangerous. You leave without investigating the body or the cabinets.")
        print("you found nothing")

    elif choice == "C":
        survivalPoints += daCh
        health -= 15
        timeRemaining -= 4
        oxygen -= 8
        print("You climb onto a medical cabinet and remove the ventilation cover. Something rushes toward you from the darkness. You barely manage to escape, but it scratches your arm.")
        print("you found nothing and lose health")

    show_stats()


def scenario_2():
    global health, oxygen, power, survivalPoints, timeRemaining
    global keycard, ammunition, enePistol, eneAmmo
    global creatureResearchData, engAccessCode, electricalTool, powerCell

    print("-"*80)
    print(dedent("""
    Scenario 2: The Security Checkpoint
    You enter the main corridor.

    The lights flicker, and the emergency announcement system begins repeating the same message:

    "Warning. Unauthorized biological presence detected. Lockdown in progress."

    At the end of the corridor, you see a security checkpoint. A locked door separates you from the central operations deck.

    You notice three possible ways forward.

    What do you do?
    Choice A: Search the security officer's body from the medical bay, if you haven't already.


    Choice B: Attempt to bypass the security terminal.

    Choice C: Force the security door open.
    """))

    choice = get_choice()

    if choice == "A":
        if keycard:
            ammunition = True
            print("you discovered a spare ammunition magazine")
        survivalPoints += exCh
        timeRemaining -= 2
        oxygen -= 4
        keycard = True
        inv.append("keycard")
        print("You retrieve his security keycard. It grants access to restricted areas of the station.")
        print("You gained Security Keycard Level 1.")

    elif choice == "B":
        survivalPoints += nuCh
        timeRemaining -= 3
        oxygen -= 6
        power -= 5
        print("You use your technical knowledge to override the checkpoint. The process works, but the terminal consumes some emergency power.")
        print("you can now access the security checkpoint")

    elif choice == "C":
        survivalPoints += daCh
        health -= 20
        timeRemaining -= 5
        oxygen -= 10
        print("You repeatedly strike the door's control panel. Eventually, the door opens, but the damaged electrical system releases a powerful shock.")

    show_stats()


def scenario_3():
    global health, oxygen, power, survivalPoints, timeRemaining
    global keycard, ammunition, enePistol, eneAmmo
    global creatureResearchData, engAccessCode, electricalTool, powerCell

    print("-"*80)
    print(dedent("""
    Scenario 3: The Crew Quarters
    You enter the crew quarters.

    Personal belongings are scattered everywhere. Some beds appear to have been abandoned in a hurry. A coffee cup floats near the ceiling, and someone's personal computer is still running.

    You find a recording from Dr. Elena Vasquez, the station's lead scientist.

    "We made a mistake. The specimen wasn't dead. It was adapting. Captain ordered us to move it to the lower laboratory, but I don't think it should ever have been brought aboard."

    The recording ends abruptly.

    You hear a metallic scraping sound coming from the next room.

    What do you do?
    Choice A: Search the crew quarters for useful equipment.

    Choice B: Examine Dr. Vasquez's computer.

    Choice C: Hide inside one of the sleeping compartments.
    """))

    choice = get_choice()

    if choice == "A":
        enePistol = True
        eneAmmo = 1
        if ammunition:
            print("you load the weapon")
        survivalPoints += exCh
        timeRemaining -= 3
        oxygen -= 6
        print("You discover a compact energy pistol inside a locked storage compartment.")
        inv.append("compact energy pistol")

    elif choice == "B":
        survivalPoints += goCh
        timeRemaining -= 4
        oxygen -= 8
        creatureResearchData = True
        engAccessCode = True
        print("You discover a research report explaining that the creature is sensitive to intense electrical energy.")
        print("You also find a partial access code for the engineering deck.")

    elif choice == "C":
        coin = ["Heads", "Tails"]
        result = random.choice(coin)
        if result == "Tails":
            print("you fell asleep while hiding and suffocated before finding any other oxygen capsules")
            sys.exit(0)
        survivalPoints += poCh
        health -= 5
        timeRemaining -= 5
        oxygen -= 10
        print("You wait for the noise to disappear. Unfortunately, the compartment has a damaged oxygen regulator, causing you to waste valuable breathable air.")

    show_stats()


def scenario_4():
    global health, oxygen, power, survivalPoints, timeRemaining
    global keycard, ammunition, enePistol, eneAmmo
    global creatureResearchData, engAccessCode, electricalTool, powerCell

    print("-"*80)
    print(dedent("""
    Scenario 4: The Engineering Deck
    You reach the engineering deck.

    The reactor is unstable. Electrical sparks shoot from exposed cables, and the station's power supply is dangerously low.

    You discover that the reactor can be stabilized, but doing so requires a functioning control terminal.

    You also notice a maintenance locker containing several tools.

    What do you do?
    Choice A: Use the engineering access code to stabilize the reactor.

    Choice B: Search the maintenance locker.

    Choice C: Attempt to restart the reactor without examining the controls.
    """))
    choice = get_choice()

    if choice == "A":
        power += 30
        survivalPoints += exCh
        timeRemaining -= 5
        oxygen -= 10
        print("You access the control terminal and successfully restart the auxiliary power system.")
        print("The station's lights turn on, and several security doors become operational again.")

    elif choice == "B":
        electricalTool = True
        powerCell = True
        if ammunition:
            if powerCell:
                print("you forgot you aren't suppose to put the ammo and cell in the same pocket and exploded you legs causing you to bleed out")
                sys.exit(0)
        survivalPoints += goCh
        timeRemaining -= 2
        oxygen -= 4
        print("You find a portable electrical tool and a spare power cell.")
        print("These could help you repair equipment or defend yourself.")

    elif choice == "C":
        coin = ["Heads", "Tails"]
        result = random.choice(coin)
        if result == "Tails":
            print("reactor explodes")
            sys.exit(0)
        survivalPoints += daCh
        health -= 10
        timeRemaining -= 3
        oxygen -= 6
        power -= 15
        print("You activate the wrong sequence. The reactor releases a small energy surge, damaging the surrounding equipment.")

    show_stats()


def scenario_5():
    global health, oxygen, power, survivalPoints, timeRemaining
    global keycard, ammunition, enePistol, eneAmmo
    global creatureResearchData, engAccessCode, electricalTool, powerCell

    print("-"*80)
    print(dedent("""
    Scenario 5: The Ventilation System
    You hear movement above you.

    The ventilation system runs throughout the entire station, connecting nearly every room. You approach a maintenance hatch and notice deep claw marks along its edges.

    Suddenly, your communication device activates.

    A distorted voice whispers:

    "Commander... it's not one of us anymore..."

    The transmission cuts out.

    You realize that whatever is inside the ventilation system may be following you.

    What do you do?
    Choice A: Use the electrical tool to overload the ventilation system.

    Choice B: Seal the ventilation access points.

    Choice C: Enter the ventilation system to investigate.

    """))
    choice = get_choice()

    while choice == "A" and not electricalTool:
        print("Tool not in inventory. Choose B or C.")
        choice = get_choice()

    if choice == "A":
        power -= 10
        survivalPoints += exCh
        timeRemaining -= 3
        oxygen -= 6
        print("You redirect electricity into the ventilation fans. A loud screech echoes throughout the station.")
        print("Something falls from the ventilation shaft and disappears into the darkness.")
        print("At the moment you are safe and can rest assured you averted the main danger. Move with confidence but still move with caution")

        show_stats()
        sys.exit(0)

    elif choice == "B":
        survivalPoints += goCh
        timeRemaining -= 4
        oxygen -= 8
        print("You manually close the maintenance hatches and lock them.")
        print("This temporarily restricts the creature's movement.")

    elif choice == "C":
        coin = ["Heads", "Tails"]
        result = random.choice(coin)
        if result == "Tails":
            print("your head is eaten")
            sys.exit(0)
        survivalPoints += daCh
        health -= 25
        timeRemaining -= 5
        oxygen -= 10
        print("You crawl inside with your flashlight. You discover strange biological material covering the walls")
        print("Before you can turn around, something attacks from behind.")
        print("You escape, but suffer serious injuries.")

    show_stats()


def main():
    for scenario in (scenario_1, scenario_2, scenario_3, scenario_4, scenario_5):
        scenario()


if __name__ == "__main__":
    main()
