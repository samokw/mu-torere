# Mu-Torere
A quick 2-player strategy game where a piece can only have one possible move at a time.

![GUI](assets/gui_start.png)

## Table of Contents
1. [About Mu-Torere](#about-mu-torere)
2. [Installing and Running the Program](#installing-and-running-the-program)
3. [Guide and Demo](#guide-and-demo)
4. [Developer Contact](#developer-contact)
5. [License](#license)

## About Mu-Torere
Mu-Torere is a game for 2 players originating from the Maori people. 

Players are presented with an 8-point star, with a space on every point of the star and one in the middle. Each player is given 4 pieces, taking the right and left sides of the star, with the middle spot left open.

On a player's turn, they may only move pieces in the following cases:
* The piece is adjacent to an enemy piece: Move to the middle spot.
* The piece has an empty spot beside it, not counting the middle: Move to that spot.
* The piece is in the middle: Move to the only other empty spot on the board.

A turn consists of exactly one move, after which the next player takes their turn, and play continues until a player has no pieces that can move, at which point they lose the game.

To win the game, the opponent must have no pieces that can move on their turn.

## Installing and Running the Program

### Prerequisites
This program requires **Python 3.11** or higher to run. You can install **Python 3.11+** from [python.org](https://www.python.org/downloads/)

### Installing and Running
1. Clone this repository:
   ```bash
   git clone https://gitlab.socs.uoguelph.ca/cis3260f25/team-12/mu-torere.git
   ```
2. Navigate to the `src/` folder:
   ```bash
   cd mu-torere/src
   ```
3. Run the program:
   ```bash
   python3 main.py
   ```
   (On Windows, you may need to use `python main.py` instead)

## Guide and Demo

### Main Menu Page

![Main Menu Page](assets/start_game.png)
![GUI Main Menu Page](assets/gui_start_game.png)

- Press S to start a new game.
- Press L to load your last saved game.
- Press I to view the Rules page.


### Instructions Page

![Instructions Page](assets/instructions.png)
![GUI Instructions Page](assets/gui_instructions.png)


### Player Turn Page

![Player Turn Page](assets/player_turn.png)
![GUI](assets/gui_start.png)

- On this screen, select a piece by typing its ID. Green numbers are Player 0 (1–4); blue numbers are Player 1 (5–8).
- If the move isn't legal, a message will appear and you can try a different piece.


### Exit + Save Page

![Exit + Save Page](assets/save+exit.png)
![GUI Exit + Save Page](assets/gui_save+exit.png)

- Press E on any turn to open the Exit + Save page and quit (optionally save first).

### Win Game

![Win Game](assets/win_game.png)
![GUI Win Game](assets/gui_win_game.png)
- The game ends when the player to move has no legal moves; the other player wins.


## Developer Contact
- Roman Blotsky — [GitHub](https://github.com/rblotsky)
- Sukhman Brar — [GitHub](https://github.com/sukhman785)
- Eyoel Matiwos — [GitHub](https://github.com/eyoelmatiwos)
- Chibuzor Okwusiuno — [GitHub](https://github.com/samokw)


## License
MIT Licence - located at [LICENCE.txt](LICENCE.txt)