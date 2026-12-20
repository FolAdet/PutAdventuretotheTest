# THE LAST SIGNAL

## 1. Project Overview

**The Last Signal** is a Python-based, interactive science fiction text adventure game that combines survival, exploration, resource management, and decision-making.

The player awakens aboard Astra-9, an advanced research station orbiting an uncharted planet. With the station's emergency power failing, the crew missing, and an unidentified creature moving through the ventilation system, the player must make strategic decisions to survive.

Every decision can affect the player's health, oxygen level, power supply, survival score, and remaining time. Players must carefully manage their resources while exploring the station and uncovering the mystery behind the disappearance of its crew.

**Development Status:** In Progress

## 2. Game Objectives

- Survive the dangerous environment aboard Astra-9.
- Discover what happened to the station's crew.
- Collect weapons, medical supplies, keycards, and equipment.
- Manage limited oxygen and power resources.
- Avoid or confront the unidentified creature.
- Restore the station's power and life-support systems.
- Ultimately determine whether to repair or escape the station.

## 3. Features

### Decision-Based Gameplay

Each scenario presents three possible actions. Different decisions produce different consequences, including resource consumption, injuries, equipment acquisition, and changes to the player's survival score.

### Dynamic Player Statistics

The game tracks five primary player statistics throughout the adventure.

| Statistic | Starting Value |
|---|---:|
| Health | 100 |
| Oxygen | 100 |
| Power | 50 |
| Survival Points | 0 |
| Time Remaining | 45 minutes |

### Health Monitoring

The statistics system provides feedback based on the player's current health.

- Health above 80: Optimal health.
- Health below 25: Low-health warning.
- Health reaching zero: Intended game-over condition.

### Resource Management

Players must balance the benefits of exploring the station against the consumption of limited resources. Oxygen decreases according to the amount of time consumed by each decision.

| Time Consumed | Oxygen Lost |
|---|---:|
| 1 minute | 2 points |
| 2 minutes | 4 points |
| 3 minutes | 6 points |
| 4 minutes | 8 points |
| 5 minutes | 10 points |

### Randomized Events

The game utilizes Python's `random` module to introduce unpredictable consequences.

Certain dangerous decisions have a 50% probability of resulting in immediate death, introducing uncertainty and risk into the gameplay.

### Inventory System

The planned inventory system allows players to collect equipment and resources throughout the adventure.

Collectible items include:

- Oxygen canisters
- Medical injections
- Security keycards
- Ammunition magazines
- Compact energy pistols
- Electrical tools
- Spare power cells
- Engineering access codes
- Creature research data

Certain items are intended to influence decisions and unlock opportunities in later scenarios.

### Input Validation

The input validation system accepts choices A, B, or C. Lowercase inputs are automatically converted to uppercase, and invalid entries prompt the player to try again.

## 4. Survival Point System

The intended scoring system rewards strategic decisions and penalizes dangerous actions.

| Decision Quality | Points |
|---|---:|
| Excellent decision | +10 |
| Good decision | +5 |
| Neutral decision | 0 |
| Poor decision | -5 |
| Dangerous decision | -10 |

Survival points are intended to contribute to the player's overall performance and final ending.

## 5. Game Scenarios

The current version contains five of the ten planned scenarios.

| Scenario | Location | Primary Challenge |
|---|---|---|
| 1 | The Medical Bay | Collect supplies and investigate suspicious activity. |
| 2 | The Security Checkpoint | Gain access to restricted areas. |
| 3 | The Crew Quarters | Discover equipment and research information. |
| 4 | The Engineering Deck | Restore power and stabilize the reactor. |
| 5 | The Ventilation System | Avoid or confront the unidentified creature. |
| 6–10 | Under development | Future gameplay expansion. |

## 6. Technologies Used

- **Python 3:** Primary programming language.
- **Random:** Generates unpredictable gameplay outcomes.
- **Sys:** Terminates gameplay during certain fatal or terminal events.
- **Pytest:** Framework for automated unit testing.
- **Command-Line Interface (CLI):** Displays scenarios and receives player input.

## 7. Project Structure

```text
The-Last-Signal/
│
├── main.py
├── intro.py
├── userChoice.py
├── userStat.py
├── inventory.py
├── test_main.py
└── README.md
```

| File | Description |
|---|---|
| `main.py` | Contains scenario logic, decision evaluation, resource management, and gameplay consequences. |
| `intro.py` | Displays the introduction, storyline, gameplay rules, and first scenario. |
| `userChoice.py` | Receives and validates player input. |
| `userStat.py` | Displays player statistics and health warnings. |
| `inventory.py` | Contains the preliminary inventory management implementation. |
| `test_main.py` | Contains unit tests for the player statistics system. |
| `README.md` | Provides project documentation. |

## 8. Installation and Setup

### Prerequisites

- Python 3.9 or newer
- A terminal or command prompt
- A Python-compatible IDE or text editor (optional)
- Pytest for running unit tests

### Installation

1. Download or clone the project repository.
2. Open the project folder in a terminal.
3. Ensure all Python files are located in the same directory.
4. Ensure the filenames match the project structure.
5. Install the testing dependency:

```bash
pip install pytest
```

### Running the Game

Execute the main Python file:

```bash
python main.py
```

The current version may require corrections described in the Known Limitations section before it can run as intended.

## 9. Game Controls

The game is controlled entirely through keyboard input.

| Input | Action |
|---|---|
| Enter | Continue through the introduction. |
| A | Select the first available action. |
| B | Select the second available action. |
| C | Select the third available action. |
| Ctrl + C | Manually terminate the game. |

## 10. Example Gameplay

```text
Scenario 1: The Medical Bay

You step away from the medical terminal
and examine the room.

What do you do?

A: Search the medical cabinets for supplies.
B: Immediately leave the medical bay.
C: Open the ventilation shaft and investigate.

Enter your choice (A, B, C): A

You found 2 oxygen canisters
and 1 medical injection.

Health: 100
Health is optimal
Oxygen: 94
Power: 50
Survival Points: 10
Time Remaining: 42
```

## 11. Unit Testing

The project includes automated unit tests using the Pytest framework.

The tests are designed to verify that the statistics display function correctly outputs the player's current statistics.

| Test Function | Purpose |
|---|---|
| `test_health()` | Verifies the displayed health value. |
| `test_oxygen()` | Verifies the displayed oxygen value. |
| `test_power()` | Verifies the displayed power value. |
| `test_survivalPoints()` | Verifies the displayed survival score. |
| `test_timeRemaining()` | Intended to verify the displayed remaining time. |

### Running Tests

```bash
python -m pytest test_main.py -v
```

The testing module uses the `capsys` fixture to capture terminal output and compare it against expected values.

The current tests require minor corrections before they can reliably validate the statistics module independently of gameplay.

## 12. Software Architecture

The project utilizes a modular programming approach to separate different gameplay responsibilities.

- **Presentation:** Displays the introduction, scenarios, and gameplay information.
- **Input Management:** Receives and validates player decisions.
- **Game Logic:** Evaluates decisions and applies their consequences.
- **State Management:** Tracks player resources and survival statistics.
- **Inventory Management:** Intended to track collected equipment.
- **Testing:** Verifies the accuracy of individual software components.

The intended gameplay flow is:

```text
Start Game
    |
Display Introduction
    |
Initialize Player Statistics
    |
Display Scenario
    |
Receive Player Input
    |
Validate Input
    |
Evaluate Decision
    |
Update Statistics and Inventory
    |
Check Survival Conditions
    |
Continue to Next Scenario
    |
Determine Final Outcome
```

## 13. Known Limitations

The project is currently under active development and has several known limitations.

- Only five of the ten planned scenarios have been implemented.
- Player input is collected once and reused across multiple scenarios.
- Some inventory-related variables are not properly initialized within the main module.
- The inventory system does not yet maintain a persistent collection of items.
- Some negative scoring operations incorrectly increase survival points.
- Automatic game-over checks for depleted health and oxygen are not fully implemented.
- Some item-dependent decisions do not properly enforce equipment requirements.
- Importing the main module during testing can trigger interactive gameplay.
- The remaining-time unit test does not currently compare its expected value against the captured output.
- A complete ending and performance evaluation system has not yet been implemented.
- The game currently operates through a command-line interface without a graphical user interface.

## 14. Planned Development

### Phase 1 — Core Gameplay Improvements

- Complete all ten scenarios.
- Correct player input handling.
- Implement a persistent inventory system.
- Correct the survival point calculations.
- Implement automatic game-over conditions.
- Resolve variable initialization and scope issues.

### Phase 2 — Software Architecture Improvements

- Refactor scenarios into independent functions.
- Introduce a main gameplay loop.
- Implement a dedicated player class using object-oriented programming.
- Create reusable resource management functions.
- Separate gameplay logic from presentation logic.
- Introduce a dedicated inventory
