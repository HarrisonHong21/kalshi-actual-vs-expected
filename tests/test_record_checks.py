"""Tests for record_checks.py on small made-up rows whose answers can be worked out by hand."""
import sys
from pathlib import Path
from statistics import NormalDist

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))
import record_checks as rc
import study

KICKOFF = pd.Timestamp("2026-10-11T17:00:00Z")


def prop(game, market_over, result, actual, line=10.5, stat="receptions", league="NFL", hours_before=1.0,
         model_over=None, underdog_line=None, underdog_over=None, prizepicks_line=None, prizepicks_over=None):
    return {
        "league": league, "event_id": game, "player": "A Player", "stat": stat, "line": line,
        "game_time": KICKOFF.isoformat(), "logged_at": (KICKOFF - pd.Timedelta(hours=hours_before)).isoformat(),
        "market_over": market_over, "model_over": model_over, "result": result, "actual": actual,
        "underdog_line": underdog_line, "underdog_market_over": underdog_over, "underdog_model_over": None,
        "prizepicks_line": prizepicks_line, "prizepicks_market_over": prizepicks_over, "prizepicks_model_over": None,
    }


def props_table(rows, tmp_path):
    df = pd.DataFrame(rows)
    paths = {}
    for league in ["NFL", "NBA"]:
        path = tmp_path / f"{league}.csv"
        df[df["league"] == league].drop(columns="league").to_csv(path, index=False)
        paths[league] = path
    return rc.load_props(paths)


def kalshi_row(game, yes_ask, no_ask, result, books_over, distance=0.5, stat="receptions", league="NFL",
               hours_before=1.0, settlement=None, yes_size=None, no_size=None, logged_day=None):
    logged = KICKOFF - pd.Timedelta(hours=hours_before)
    if logged_day:
        logged = pd.Timestamp(f"{logged_day}T16:00:00Z")
    return {
        "league": league, "event_id": game, "stat": stat, "distance": distance,
        "game_time": (logged + pd.Timedelta(hours=hours_before)).isoformat(), "logged_at": logged.isoformat(),
        "yes_ask": yes_ask, "no_ask": no_ask, "books_over": books_over, "books_under": 1 - books_over,
        "result": result, "settlement": settlement, "yes_ask_size": yes_size, "no_ask_size": no_size,
    }


def test_over_bias_is_hit_rate_minus_the_books_chance(tmp_path):
    rows = [prop("g1", 0.50, "over", 12), prop("g1", 0.50, "under", 9),
            prop("g2", 0.60, "under", 8), prop("g2", 0.60, "under", 7),
            prop("g2", 0.50, "push", 10.5), prop("g2", 0.50, "did not play", None)]   # both left out
    table = rc.over_bias_table(props_table(rows, tmp_path), resamples=50).set_index(["league", "stat"])
    row = table.loc[("NFL", "All stats")]
    assert row["props"] == 4
    assert row["actual_over"] == pytest.approx(0.25)
    assert row["books_over"] == pytest.approx(0.55)
    assert row["gap"] == pytest.approx(-0.30)


def test_props_logged_after_the_start_are_left_out(tmp_path):
    rows = [prop("g1", 0.50, "over", 12), prop("g1", 0.50, "over", 12, hours_before=-1)]
    assert len(props_table(rows, tmp_path)) == 1


def test_pickem_takes_the_side_the_books_favour_and_drops_pushes(tmp_path):
    rows = [
        prop("g1", 0.5, "over", 12, underdog_line=10.5, underdog_over=0.60),   # over favoured, hits
        prop("g1", 0.5, "under", 9, underdog_line=10.5, underdog_over=0.40),   # under favoured, hits
        prop("g2", 0.5, "over", 12, underdog_line=10.5, underdog_over=0.45),   # under favoured, misses
        prop("g2", 0.5, "over", 11, underdog_line=11.0, underdog_over=0.55),   # push: left out
    ]
    table = rc.pickem_table(props_table(rows, tmp_path), resamples=50).set_index(["league", "group"])
    every = table.loc[("NFL", "Every pick")]
    assert every["picks"] == 3
    assert every["hit"] == pytest.approx(2 / 3)
    assert every["expected"] == pytest.approx((0.60 + 0.60 + 0.55) / 3)
    rated = table.loc[("NFL", "Books rated 54%+")]
    assert rated["picks"] == 3


def test_prizepicks_receptions_below_the_books_line(tmp_path):
    rows = [prop("g1", 0.5, "over", 10, line=9.5, prizepicks_line=9.0, prizepicks_over=0.55),   # over hits
            prop("g1", 0.5, "under", 8, line=9.5, prizepicks_line=9.0, prizepicks_over=0.55),   # over misses
            prop("g2", 0.5, "under", 8, line=9.5, prizepicks_line=10.0, prizepicks_over=0.45)]  # line above: not in
    table = rc.pickem_table(props_table(rows, tmp_path), resamples=50).set_index("group")
    row = table.loc["PrizePicks whole-number receptions below the books' line, over favoured"]
    assert row["picks"] == 2
    assert row["hit"] == pytest.approx(0.5)
    assert row["expected"] == pytest.approx(0.55)


def test_model_brier_against_the_books(tmp_path):
    rows = [prop("g1", 0.6, "over", 12, model_over=0.8), prop("g2", 0.4, "under", 8, model_over=0.5)]
    row = rc.model_accuracy_table(props_table(rows, tmp_path), resamples=50).iloc[0]
    assert row["brier_model"] == pytest.approx((0.2 ** 2 + 0.5 ** 2) / 2)
    assert row["brier_books"] == pytest.approx((0.4 ** 2 + 0.4 ** 2) / 2)


def test_backtest_edge_rule_fee_and_part_way_settlement():
    # YES at 40c, books say 50%: cost 0.40 + 0.07 x 0.4 x 0.6 = 0.4168, edge 20%: bought.
    # NO at 61c, books say 50%: no edge.  A second contract settles part-way at 30c a YES.
    raw = pd.DataFrame([kalshi_row("g1", 0.40, 0.61, "yes", 0.50),
                        kalshi_row("g2", 0.40, 0.61, "scalar", 0.50, settlement=0.30),
                        kalshi_row("g3", 0.40, 0.61, "yes", 0.50, distance=1.5)])   # too far from the middle
    table = rc.backtest_table(raw, resamples=50).set_index(["league", "rule"])
    row = table.loc[("NFL", "Edge over 3%, within 1 swing, both sides")]
    cost = 0.40 + 0.07 * 0.40 * 0.60
    assert row["buys"] == 2
    assert row["return"] == pytest.approx((1.0 + 0.30 - 2 * cost) / (2 * cost))


def test_backtest_longshots_buy_every_cheap_yes():
    raw = pd.DataFrame([kalshi_row("g1", 0.10, 0.92, "no", 0.05), kalshi_row("g1", 0.15, 0.87, "yes", 0.10),
                        kalshi_row("g1", 0.20, 0.82, "yes", 0.15)])   # 20c: not a longshot
    row = rc.backtest_table(raw, resamples=50).set_index(["league", "rule"]).loc[("NFL", "Every YES at 15c or less")]
    cost = (0.10 + 0.07 * 0.10 * 0.90) + (0.15 + 0.07 * 0.15 * 0.85)
    assert row["buys"] == 2
    assert row["return"] == pytest.approx((1.0 - cost) / cost)


def test_paper_trial_counts_only_later_fresh_prices_and_caps_the_order():
    # NO at 40c with books giving the under 50%. Offered: 25 contracts, so the order is 10.
    # Fee on 10 at 40c: 16.8c, rounded up to 17c. Cost 4.17, pays 10 if the under wins.
    rows = [kalshi_row("g1", 0.61, 0.40, "no", 0.50, no_size=25, logged_day="2026-11-12"),
            kalshi_row("g2", 0.61, 0.40, "no", 0.50, no_size=25, logged_day="2026-11-01"),          # before the start date
            kalshi_row("g3", 0.61, 0.40, "no", 0.50, no_size=25, logged_day="2026-11-12", hours_before=8),  # not fresh
            kalshi_row("g4", 0.61, 0.40, "no", 0.50, logged_day="2026-11-12")]                       # no size saved
    table = rc.paper_trial_table(pd.DataFrame(rows), resamples=50).set_index("trial")
    row = table.loc["kalshi-edge-3"]
    assert row["buys"] == 1
    assert row["contracts"] == 10
    assert row["return"] == pytest.approx((10 - 4.17) / 4.17)
    assert pd.isna(row["return_low"])            # under 10 games: no range


def test_maker_trial_uses_the_maker_fee():
    rows = [kalshi_row("g1", 0.61, 0.40, "no", 0.50, no_size=10, logged_day="2026-11-24")]
    row = rc.paper_trial_table(pd.DataFrame(rows), resamples=50).set_index("trial").loc["kalshi-nfl-unders-maker"]
    cost = 4.0 + 0.05    # 0.0175 x 0.4 x 0.6 x 10 = 4.2c, rounded up to 5c
    assert row["return"] == pytest.approx((10 - cost) / cost)


def test_lognormal_curve_puts_half_above_the_median_and_more_in_the_right_tail():
    assert rc._lognormal_over(60, 60, 25) == pytest.approx(0.5)
    assert rc._lognormal_over(110, 60, 25) > 1 - NormalDist(60, 25).cdf(110)


def test_on_book_curve_keeps_one_version():
    df = pd.DataFrame({"model_version": [study.BOOK_CURVE_VERSION, "2026-11-23.1"], "x": [1, 2]})
    assert study.on_book_curve(df)["x"].tolist() == [1]
    assert len(study.on_book_curve(df.drop(columns="model_version"))) == 2


def test_paper_trial_reports_the_share_of_overs():
    rows = [kalshi_row("g1", 0.40, 0.61, "yes", 0.50, yes_size=10, logged_day="2026-11-12"),   # buys YES
            kalshi_row("g2", 0.61, 0.40, "no", 0.50, no_size=10, logged_day="2026-11-12")]     # buys NO
    row = rc.paper_trial_table(pd.DataFrame(rows), resamples=50).set_index("trial").loc["kalshi-edge-3"]
    assert row["buys"] == 2
    assert row["overs"] == pytest.approx(0.5)


# ---------- the version 1.3 checks ----------

def priced(game, yes_ask, no_ask, result, books_over=0.5, day="2026-11-10", league="NFL", stat="receivingYards",
           line=60.5, middle=55.0, distance=0.5, version=study.BOOK_CURVE_VERSION, close=None, hour=18):
    """One Kalshi row with every column study.prepare() reads, for a game on `day` (US Eastern)."""
    kickoff = pd.Timestamp(f"{day}T{hour:02d}:00:00", tz="America/New_York").tz_convert("UTC")
    return {"league": league, "event_id": game, "player": "A Player", "stat": stat, "line": line,
            "middle": middle, "distance": distance, "yes_ask": yes_ask, "no_ask": no_ask, "result": result,
            "books_over": books_over, "books_under": 1 - books_over, "model_version": version,
            "close_yes_mid": close, "game_time": kickoff.isoformat(),
            "logged_at": (kickoff - pd.Timedelta(hours=1)).isoformat()}


def test_held_out_starts_the_day_after_the_last_version_1_2_game_in_each_league():
    rows = pd.DataFrame([priced("a", 0.5, 0.51, "yes", day="2026-11-19"),
                         priced("b", 0.5, 0.51, "yes", day="2026-11-20"),
                         # 11:30 pm Eastern on 17 November is already the 18th in UTC: still a version 1.2 game
                         priced("c", 0.5, 0.51, "yes", day="2026-11-17", league="NBA", hour=23),
                         priced("d", 0.5, 0.51, "yes", day="2026-11-18", league="NBA")])
    assert rc.held_out(rows).tolist() == [False, True, False, True]


def test_holdout_table_scores_each_set_of_games_separately():
    # Version 1.2 games: midpoint 50c and half pay out (gap 0). Later games: all pay out (gap +50 points).
    rows = []
    for g in range(12):
        rows += [priced(f"old{g}", 0.51, 0.51, "yes"), priced(f"old{g}", 0.51, 0.51, "no")]
        rows += [priced(f"new{g}", 0.51, 0.51, "yes", day="2026-12-05"),
                 priced(f"new{g}", 0.51, 0.51, "yes", day="2026-12-05")]
    raw = pd.DataFrame(rows)
    table = rc.holdout_table(study.prepare(raw), raw, resamples=50).set_index("claim")
    row = table.loc["Kalshi: paid out minus the midpoint, all contracts"]
    assert row["v12_value"] == pytest.approx(0.0)
    assert row["later_value"] == pytest.approx(0.5)
    assert row["later_count"] == 24 and row["later_games"] == 12
    assert row["verdict"] == "a gap appeared (range excludes zero)"
    # no prop files given: the prop claims have nothing to score
    assert table.loc["NFL props: over hit minus the books' chance", "verdict"] == "too few later games"


@pytest.mark.parametrize("v12, later, games, verdict", [
    ((-0.03, -0.06, -0.01), (-0.02, -0.04, -0.01), 20, "held (range excludes zero)"),
    ((-0.03, -0.06, -0.01), (-0.01, -0.04, 0.02), 20, "same sign (range includes zero)"),
    ((-0.03, -0.06, -0.01), (0.04, -0.01, 0.08), 20, "opposite sign (range includes zero)"),
    ((-0.03, -0.06, -0.01), (0.04, 0.01, 0.08), 20, "reversed (range excludes zero)"),
    ((0.00, -0.02, 0.01), (0.02, 0.01, 0.03), 20, "a gap appeared (range excludes zero)"),
    ((0.00, -0.02, 0.01), (0.01, -0.01, 0.03), 20, "still no measurable gap"),
    ((-0.03, -0.06, -0.01), (0.30, 0.30, 0.30), 1, "too few later games"),
])
def test_verdict(v12, later, games, verdict):
    row = {"v12_value": v12[0], "v12_low": v12[1], "v12_high": v12[2],
           "later_value": later[0], "later_low": later[1], "later_high": later[2], "later_games": games}
    assert rc._verdict(row) == verdict


def test_yards_curve_table_splits_nfl_yards_by_curve_version():
    rows = [priced("g1", 0.31, 0.71, "yes", books_over=0.25),
            priced("g2", 0.31, 0.71, "no", books_over=0.40, version=rc.NEW_CURVE_VERSION, day="2026-12-05"),
            priced("g3", 0.31, 0.71, "no", stat="receptions"),                  # not a yards stat
            priced("g4", 0.31, 0.71, "no", league="NBA", stat="points")]       # not the NFL
    table = rc.yards_curve_table(study.prepare(pd.DataFrame(rows)), resamples=50).set_index("curve")
    assert table["contracts"].tolist() == [1, 1]
    assert table.loc["Normal (to 22 November)", "book_expected"] == pytest.approx(0.25)
    assert table.loc["Log-Normal (from 23 November)", "book_expected"] == pytest.approx(0.40)
    assert table.loc["Log-Normal (from 23 November)", "kalshi_expected"] == pytest.approx(0.30)


def test_closing_table_counts_moves_toward_the_books():
    # Every scan midpoint is 50c (YES ask 51c, NO ask 51c).
    rows = [priced("g1", 0.51, 0.51, "yes", books_over=0.60, close=0.55),   # books above, close moved up: toward
            priced("g1", 0.51, 0.51, "no", books_over=0.60, close=0.45),    # books above, close moved down: away
            priced("g2", 0.51, 0.51, "yes", books_over=0.52, close=0.60),   # books within 3c: not a disagreement
            priced("g2", 0.51, 0.51, "no", books_over=0.40, close=0.50),    # close didn't move
            priced("g3", 0.51, 0.51, "no", books_over=0.40)]                # no close saved: left out
    row = rc.closing_table(study.prepare(pd.DataFrame(rows)), resamples=50).iloc[0]
    assert row["contracts"] == 4
    assert row["moves"] == 2
    assert row["toward_books"] == pytest.approx(0.5)
    assert row["brier_scan"] == pytest.approx(0.25)
    assert row["brier_close"] == pytest.approx((0.45 ** 2 + 0.45 ** 2 + 0.4 ** 2 + 0.5 ** 2) / 4)
    assert row["brier_books"] == pytest.approx((0.4 ** 2 + 0.6 ** 2 + 0.48 ** 2 + 0.4 ** 2) / 4)


def test_new_checks_skip_data_without_versions_or_closes():
    df = study.prepare(pd.DataFrame([priced("g1", 0.51, 0.51, "yes")]).drop(columns=["model_version", "close_yes_mid"]))
    assert rc.yards_curve_table(df).empty
    assert rc.closing_table(df).empty
