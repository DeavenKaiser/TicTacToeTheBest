# Rock, Paper, Scissors

Play Rock, Paper, Scissors against the computer in your terminal. Ties are
replayed, and the score carries across as many rounds as you want to play.

![A game in the terminal: a tie, a loss, then two wins, ending with a final score of you 2, computer 1](screenshot.png)

## Run it

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/).
2. Download the latest release from this repository's **Releases** page and choose **Extract All**.
3. Open a terminal in the extracted folder and run:

   ```
   python main.py
   ```

If the terminal says `python` is not recognized, run `py main.py` instead.
The game uses only Python's standard library, so there is nothing else to install.

## How to play

- Enter **1** for rock, **2** for paper or **3** for scissors.
- Rock beats scissors, scissors beats paper, and paper beats rock.
- A tie does not count as a round. You and the computer choose again.
- After each round, enter **Y** to play another round or **N** to stop and see the final score.

## License

MIT. See [LICENSE](LICENSE).
