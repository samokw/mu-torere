# Mu-Torere
A quick 2-player strategy game where a piece can only have one possible move at a time.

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
1. Download this project to your computer
2. Open a terminal and navigate to the `src/` folder of this project
3. Run `python main.py` (or `python3 main.py` if the `python` command is unavailable)

## Guide and Demo
– User guide/demo—Explain how a user should use the game, show your game in action (e.g. a sequence of screenshots or a gif)

## Developer Contact
– Contact—who made this game (names of the developers with links to github, webpage if available)
Roman Blotsky [Github](https://github.com/rblotsky)
Sukhman Brar [Github](https://github.com/sukhman785)
Eyoel Matiwos [Github](https://github.com/eyoelmatiwos)
Chibuzor Okwusiuno [Github](https://github.com/samokw)


## License
MIT Licence - located at [LICENCE.txt](LICENCE.txt)