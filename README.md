# Discord bot scripts & simulators

Scripts that play the games of Discord bots, and simulators that show what a bet in them is worth before you make it. So far all of them are for [Dank Memer](https://dankmemer.lol/).

They are on [my website](https://doaor.com/works/projects.html#discord) too. The simulators run there in the browser, and the app can be tried with a pretend bot behind it.

## The main script

![The dashboard, with made-up numbers](docs/app.jpg)

`dank_app.py` is one window with a terminal and a live dashboard. In the terminal you choose the accounts and what they should do. `dank_bot.py` opens a browser for each of them, sends the commands, presses the buttons that come back and reads every answer. `dashboard.html` adds up the coins and items, draws them over time and works out what the next hours should bring.

**It is here to read and to look at.** Discord does not allow scripts to run normal accounts, so using it can cost you yours.

It runs on Windows with the Brave browser:

```powershell
python -m pip install -r requirements-app.txt
python dank_app.py
```

What it saves (accounts, browser profiles, statistics) stays next to the script, and `.gitignore` keeps it out of the repository.

## The simulators

Two small Flask apps that play a thousand rounds of a Dank Memer-style lottery or fight bet in one click, so you can see what a strategy does before risking your coins.

![Lottery simulator results](docs/lottery.jpg)

**Lottery:** choose your cash, your stake and the size of the pot. Your chance of winning is your share of the tickets, and the winner takes 75% of the pot.

**Fight betting:** bet a percentage of your cash each round. The bet shrinks after three wins, grows after five losses, and never passes 20% of your cash.

![Fight simulator results](docs/fight.jpg)

## What the numbers say

I ran each simulator thousands of times with its default settings, at 1,000 rounds per run:

| | Lottery | Fight betting |
| --- | ---: | ---: |
| Runs that ended in profit | About 3% | 48% |
| Typical result | Lose about 25% of each stake on average | Median run ends with 92% of its starting cash |

The lottery result is no accident: the 25% tax means every ticket is worth 75% of its price. The fight odds are my own model, not the bot's real ones.

## Run the simulators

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

[MIT](LICENSE). A fan project about pretend money. I have nothing to do with the people behind these bots.
