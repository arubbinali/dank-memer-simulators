import random

import pytest

import fight_sim_webapp as fight
import lottery_sim_webapp as lottery


@pytest.mark.parametrize("module", [fight, lottery])
def test_page_loads_and_runs(module):
    client = module.app.test_client()
    assert client.get("/").status_code == 200
    page = client.post("/", data={"rounds": 25})
    assert page.status_code == 200
    assert b"Rounds run: 25" in page.data


def test_fight_bets_never_exceed_a_fifth_of_the_bankroll():
    random.seed(1)
    cash = 1_000_000
    rows, *_ = fight.fight_sim_safe(cash, bet_percent=50, rounds=200)
    for row in rows:
        assert row["bet_amount"] <= cash * 0.2 + 1
        cash = row["remaining_cash"]


def test_lottery_balance_adds_up():
    random.seed(1)
    rows, cash, wins = lottery.run_simulation(rounds=300)
    assert cash == 10_000_000_000 + sum(r["net_gain"] for r in rows)
    assert wins == sum(r["win"] for r in rows)
