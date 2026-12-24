# Dank Memer Simulators

Two small Flask apps that play a thousand rounds of a Dank Memer-style lottery or fight bet in one click, so you can see what a strategy does before risking your coins.

![Lottery simulator results](docs/lottery.jpg)

## The simulators

**Lottery:** choose your cash, your stake and the size of the pot. Your chance of winning is your share of the tickets, and the winner takes 75% of the pot.

**Fight betting:** bet a percentage of your cash each round. The bet shrinks after three wins, grows after five losses, and never passes 20% of your cash.

![Fight simulator results](docs/fight.jpg)

## What the numbers say

I ran each simulator 1,000 times with its default settings, at 1,000 rounds per run:

| | Lottery | Fight betting |
| --- | ---: | ---: |
| Runs that ended in profit | 2.2% | 48% |
| Typical result | Lose about 25% of each stake on average | Median run ends with 92% of its starting cash |

The lottery result is no accident: the 25% tax means every ticket is worth 75% of its price. The fight odds are my own model, not the bot's real ones.

## Run it

You need Python 3.10+.

```powershell
git clone https://github.com/arubbinali/dank-memer-simulators.git
cd dank-memer-simulators
python -m pip install -r requirements.txt
python lottery_sim_webapp.py
```

Then open <http://127.0.0.1:5000>. For the other one, run `python fight_sim_webapp.py`.

## Tests

```powershell
python -m pip install pytest
python -m pytest
```

## License

[MIT](LICENSE). This is a fan project using pretend currency, not affiliated with Dank Memer.
