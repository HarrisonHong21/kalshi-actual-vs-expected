# Do Kalshi prices match what happened?

**An actual-versus-expected study of prediction-market and sportsbook prices, and what my app's
pre-game record ruled in and out.** Harrison Hong, December 2026.

**Interactive results page:** https://harrisonhong21.github.io/kalshi-actual-vs-expected/
(switch between leagues and see every price band with its range).
A one-page version is in [one_page_summary.pdf](one_page_summary.pdf).

![tests](https://github.com/HarrisonHong21/kalshi-actual-vs-expected/actions/workflows/tests.yml/badge.svg)
![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24177577.svg)](https://doi.org/10.5281/zenodo.24177577)

## Summary

A Kalshi contract priced at 10 cents implies about a 10% chance. A sportsbook's de-vigged price
on an over implies a chance too. This study checks both against what happened, using the record
my app saved before each game: 38,360 settled Kalshi player-prop contracts from 185 NFL and NBA
games (5 October to 20 December 2026), and 3,168 NFL and 5,700 NBA graded sportsbook props. It then tries the
rules for buying Kalshi contracts that the app was built to test. Version 1.3 adds a month of
games that version 1.2 never saw, and checks each of its findings on them.

1. **Across the whole record, no measurable gap between Kalshi prices and outcomes, but one
   opened in the newer games.** Measured at the midpoint between the buy and sell price, every
   price band paid out within -0.3 to +1.3 points of what the price implied,
   and no band's 95% range excludes zero. On the 60 games played since version 1.2,
   though, contracts paid out +2.0 (+0.7 to +3.3) points more often than the midpoint said, led by the
   NFL at +3.3 (+0.9 to +5.7) points on 20 games.
2. **What a Kalshi buyer would have lost was the cost of trading.** Buying YES on every contract
   at the quoted ask would have returned -5.6% (95% range -8.2% to -3.4%). The half-spread
   and the fee, both known before buying, came to 6.3% of the money spent, more than the
   whole loss. They add up to 46% of the price under 5 cents and 3% at 80 cents
   and up. This is a hypothetical return at quoted prices, not a trading record.
3. **The NFL overs finding did not hold.** Version 1.2 found sportsbooks priced NFL overs too
   high. In the 20 NFL games since, the over beat the books' chance by
   +4.1 (-0.1 to +8.4) points, so across all 3,168 NFL props the gap is now -1.5
   (range -3.9 to +0.8). Rushing yards still lean under: -7.1 (range
   -10.7 to -3.6) on 530 props.
4. **The app's new Log-Normal curve fixed the far NFL tail on live prices, and moved where it
   disagrees with Kalshi.** On NFL yards lines 2 or more swings above the books' middle, priced
   live since 23 November, 4.6% paid out; the curve said 6.8% and Kalshi
   4.8%. On lines up to one swing below the middle the curve now sits above Kalshi:
   72.0% against 66.2%, with 73.2% paying out.
5. **The buying rule that led version 1.2 failed on new games; the main paper trial is
   borderline.** NFL unders at an edge over 3% returned -14.5% (-39.8% to +14.4%) on
   28 later buys. The paper trial fixed in advance returned +5.2%
   (+0.0% to +10.9%) on 848 buys from 23 games, 92% of them
   overs: its range only just clears zero, in the same weeks NFL overs ran high. NBA longshots
   and the old projection model kept doing worse than the sportsbooks.
6. **Kalshi's NFL prices drifted toward the sportsbooks before the start; NBA prices did not.**
   Where the two disagreed by more than 3 cents and Kalshi's price then moved, it moved toward
   the books 67.1% of the time in the NFL (range 60.6% to 73.1%) and 50.4% in the
   NBA. Closing prices were saved for only 9 NFL games, so this is a lead.

Points 1, 3, 4 and 5 share one cause this study cannot separate: in the NFL games since 23
November, overs and YES contracts came in more often than either market priced, in the same
weeks the app switched curves and the paper trials ran. Several things that look like findings
are not established, and results for a single league, stat or rule are exploratory: with this
many comparisons, some ranges will exclude zero by chance.

The returns here are back-tests and paper trades on saved prices. No money was traded, and none
of this is betting advice.

## What this project demonstrates

- **Framing a question so data can answer it.** An insurer's actual-versus-expected test, applied
  to market prices: did contracts priced near 10 cents pay out about 10% of the time?
- **Honest uncertainty.** Every result has a 95% range from resampling whole games, because a
  player's contracts in one game win or lose together. A credibility standard says which bands
  have enough data to lean on.
- **Separating causes.** The loss a buyer would have taken is split exactly into the half-spread,
  the fee and the midpoint being wrong, so a cost known in advance is not mistaken for a pricing error.
- **Testing ideas on data they have not seen.** Rules found by looking at the data are labelled
  as such. The paper trials were frozen on a start date, and every version 1.2 finding is
  checked again on the games played after it.
- **Reporting what failed.** Version 1.2's overs finding and its best buying rule did not survive
  new games, and this version says so in the summary.
- **Work someone else can check.** One entry script, tests for each calculation that run on
  GitHub on every push, a test that this README quotes the script's output exactly, sample data
  to run it on, and a results page built from the same tables.

## The question

Insurers compare what they priced for with what happened, and call it an actual-versus-expected
study. A prediction market sets a price on an event, and so does a sportsbook, so the same test
applies: of the contracts priced near 10 cents, did about 10% pay out? Of the overs the books
gave a 50% chance, did half hit? If not, is the price wrong, or is the buyer just paying to
trade? And does a finding survive games it has not seen?

## Data

- **Source.** My own app logs sportsbook odds for player props (from The Odds API), the
  Underdog and PrizePicks pick'em lines, and Kalshi's prices to buy YES and NO on the same
  players, before each game. Kalshi results are Kalshi's own settlements; prop results come from
  box scores.
- **Kalshi contracts.** Each one asks whether a player will go over a line: passing, rushing and
  receiving yards, receptions and passing touchdowns in the NFL; points, rebounds, assists and
  three-pointers in the NBA. A player has a ladder of lines in each game.
- **Kalshi size.** 39,409 rows were read. 267 were settled part-way (for example, the
  player left the game) and are left out, and contracts not settled yet are left out too.
  38,360 settled contracts have both a buy and a sell price, so they have a midpoint. They cover
  185 games (72 NFL, 113 NBA) and 2,470 player-games. The data checks table below has
  the full count.
- **Sportsbook props.** One row per prop: the sportsbooks' de-vigged chance of the over at their
  consensus line, the old projection model's chance, the pick'em lines with the books' chance at
  each, and what happened. 3,168 NFL props from 90 games and 5,700 NBA props from
  121 games were graded over or under; pushes and players who did not play are left out.
- **Collection.** Each scan of a game saves one row per contract or prop with the time of the
  scan. If a game was scanned more than once before it started, the latest scan replaces the
  earlier one, and the app does not save prices for a game that has started. No Kalshi ticker
  appears twice.
- **Timing.** Kalshi prices were logged a median of 1.5 hours before the start for NFL
  games and 1.5 hours for NBA games. 87% of contracts were logged within 6 hours of
  the start, and the longest gap was 117 hours. Before 23 November the data records when
  the app read each price, not when the quote was last updated, so the age of those quotes is
  unknown. From 23 November each row carries the time the sportsbook odds were fetched instead.
- **Which games.** The games are the ones my app scanned, some by hand and some automatically
  shortly before the start, and only while the app was running. From 14 December the app tries
  to scan every NFL and NBA game; when its monthly data allowance runs short, a fixed random draw
  on each game's ID decides which games to skip. The games are not every game played and not a
  random sample. Few NFL games were scanned from mid-November to early December, so almost all
  the later NFL games come from the two weeks to 20 December.
- **Cutoff.** Version 1.3 uses the record as copied on 20 December 2026. The last settled games
  were on 20 December (NFL) and 19 December (NBA). Contracts and props from games not settled by
  then are left out.
- **Not in this repository.** The raw data and the app that collected it are not included. The
  tables in [output/](output/) are archived results: they cannot be regenerated from this
  repository alone. [sample_data/](sample_data/) has made-up data in the same layout, so the code
  can be run and checked, but not the historical numbers.

The script counts what it read and what it left out, and only uses prices logged before the
game started. `output/data_quality.csv` also holds a SHA-256 fingerprint of each Kalshi input
file, which identifies the exact data behind these results.

| Check | NFL | NBA |
|---|---|---|
| Rows read | 18,271 | 21,138 |
| Logged after the game started (left out) | 0 | 0 |
| Settled part-way (left out) | 60 | 207 |
| Not settled yet (left out) | 0 | 402 |
| Settled yes or no | 18,211 | 20,529 |
| No price to sell YES, so no midpoint | 123 | 257 |
| In the analysis | 18,088 | 20,272 |
| Duplicate tickers | 0 | 0 |
| Book-curve version stamped on the rows | 2026-10-05.1, 2026-11-23.1 | 2026-10-05.1, 2026-11-23.1 |
| Priced on the newer curve (kept for prices, left out of curve comparisons) | 5,736 | 6,627 |
| Games | 72 | 113 |
| Player-games | 1,038 | 1,432 |
| First game | 2026-10-05 | 2026-10-20 |
| Last game | 2026-12-20 | 2026-12-19 |

The script also stops with an error if a price is blank or outside 0 to 1, if a price to buy
YES is below the price to sell it, or if a result is not one it knows.

**Who was left out for having no midpoint.** 380 settled contracts had a price to buy YES but
nobody offering to buy it from you, so there is no price to sell and no midpoint.

| League | Group | Contracts | Average ask | Asking under 10c | Paid out | Book curve said |
|---|---|---|---|---|---|---|
| NFL | In the analysis | 18,088 | 33.3c | 22.6% | 32.5% | 32.3% |
| NFL | Left out: no price to sell YES | 123 | 5.1c | 96.7% | 1.6% | 2.6% |
| NBA | In the analysis | 20,272 | 42.4c | 13.9% | 41.2% | 42.1% |
| NBA | Left out: no price to sell YES | 257 | 6.2c | 85.2% | 4.3% | 4.1% |

- **They are mostly longshots.** 96.7% of the NFL ones and 85.2% of the NBA ones were asking
  under 10c, and they rarely paid out.
- **What that means for the results.** The study describes contracts with a quote on both
  sides. The thinnest longshots, where a buyer faces the worst terms, are under-represented.

## Method

- **Expected.** For Kalshi, the midpoint between the price to buy YES and the price to sell it.
  The price to sell YES is 1 minus the price to buy NO. For sportsbooks, the de-vigged chance of
  the over at the books' consensus line.
- **Actual.** The share of contracts that paid out, or of props that went over.
- **What the results describe.** The contracts Kalshi listed for these games, each counted
  once. A player with a longer ladder of lines counts for more, so this is not the same as a
  typical player or a typical game. The robustness section gives each player-game, and each
  game, equal weight instead.
- **Price bands.** Under 5c, 5-10c, 10-20c, 20-50c, 50-80c, and 80c and up, by midpoint.
- **Ranges.** A player's contracts in one game win or lose together, so the contracts are not
  independent. Every 95% range comes from resampling whole games 2,000 times and keeping each
  game's contracts together. The standard error of each band's gap from that resampling was 1.1
  to 2.0 times the standard error that independent contracts would give.
- **Credibility.** The classical standard of 1,082 expected events for full credibility, applied
  to a yes-or-no outcome. It means a 90% chance of being within 5% of the true rate, which is a
  different yardstick from the 95% ranges; the two are reported side by side, not combined. The
  "by game" figure is an approximation: it shrinks the number of contracts by the square of the
  standard-error ratio above.
- **Return.** A hypothetical: buy one order of every contract at the quoted ask, pay the fee, and
  hold to settlement. It is not a record of trades.
- **Fee.** Kalshi's taker fee is 0.07 x price x (1 - price) per contract, rounded up to the next
  cent on the whole order. On 10 November 2026 Kalshi's API listed all ten contract series in
  this data with that formula and a multiplier of 1. The study uses a 10-contract order, chosen
  after seeing how much the rounding matters on a single contract. A resting (maker) order pays
  0.0175 x price x (1 - price) instead; that is used only where an order would rest, in the
  midpoint scenario and the maker paper trial.
- **Buying rules.** A side is bought when the books' chance for it, divided by its cost (the ask
  plus the taker fee before rounding), is more than 3% above 1, and its line is within one
  swing of the books' middle. One contract per side, as the app's own back-test counts it; a
  contract settled part-way pays its settlement value. The chance is the one the app gave at the
  time, so NFL games from 23 November are scored on the new curve.
- **Paper trials.** Each trial's rule was written into the app with a start date and not edited
  after. Only Kalshi prices saved on or after that date and within 6 hours of the start count.
  Each order buys up to 10 contracts, never more than were on offer, and pays the fee as charged
  on that order.
- **Held-out games.** Version 1.2 analysed games up to 19 November (NFL) and 17 November (NBA),
  by US Eastern date. Every later game is held out: version 1.2's findings were made without
  its results. Each finding is worked out on both sets of games, and a verdict is given only
  when the later games number at least 10.
- **Book curve versions.** The app's curve changed on 23 November (version 2026-11-23.1): NFL
  yards moved from a Normal to a Log-Normal curve, among other changes. Comparisons with the book
  curve in finding 3 use only rows priced under the first version, 2026-10-05.1, so two curves
  are never averaged together. Rows priced under the newer version are kept for everything that
  does not compare curves, and the new curve is checked on its own in finding 5.
- **Closing prices.** From 1 December the app saves Kalshi's midpoint once more in the 15
  minutes before the start. Finding 8 compares it with the midpoint at the scan.

## What was decided when

Nothing in this study was registered in advance, except the paper trials. This is my own account
of the order of decisions.

Chosen at the first look at the Kalshi data and not changed since:

- the six price bands;
- the midpoint as the expected chance;
- the return formula: buy at the ask, pay the fee, hold to settlement;
- resampling whole games for every range;
- the 6-hour cutoff for a "fresh" scan.

Chosen later, after seeing results:

- the 10-contract order size for the fee;
- the 5% line for a rare outcome and the distance bands in finding 3;
- the cost-of-trading yardstick in finding 1, and the cost hurdle in finding 2;
- every check in the robustness section;
- every buying rule in finding 6. The 3% edge cutoff was found after cutting earlier results
  about 50 different ways, and the unders, overs and longshot splits after that;
- the groups in finding 7, and the 54% line for pick'em;
- in version 1.3: the curve comparison in finding 5, the closing-price check and its 3-cent
  line in finding 8. I had looked at the newer games in the app before adding them.

The held-out split in finding 9 is set by version 1.2's last game, and the findings it tests
are the ones version 1.2's summary reported. I added the league rows for the Kalshi gap after
seeing the pooled result. Frozen in advance: the paper trials. The first two started on 10
November 2026 and the next two on 23 November.

## Findings

### 1. No measurable gap across the whole record, but one in the newer games

![Actual minus expected by price band](charts/actual_vs_expected.png)

| Price band | Contracts | Paid out | Expected | Gap in points (95% range) | Credibility if independent | Credibility by game |
|---|---|---|---|---|---|---|
| under 5c | 3,326 | 3.2% | 3.5% | -0.3 (-1.0 to +0.5) | 0.33 | 0.27 |
| 5-10c | 5,067 | 7.4% | 7.1% | +0.3 (-0.7 to +1.2) | 0.60 | 0.45 |
| 10-20c | 6,477 | 14.3% | 14.5% | -0.2 (-1.4 to +1.0) | 1.00 | 0.72 |
| 20-50c | 10,768 | 33.5% | 33.7% | -0.2 (-1.6 to +1.2) | 1.00 | 1.00 |
| 50-80c | 8,818 | 65.5% | 64.6% | +0.9 (-0.7 to +2.3) | 1.00 | 1.00 |
| 80c and up | 3,904 | 87.9% | 86.5% | +1.3 (-0.0 to +2.6) | 1.00 | 1.00 |

- **Both leagues together:** no band's range excludes zero.
- **What that does and doesn't show.** A range that includes zero means the data found no gap,
  not that there is none. The ranges allow a gap of up to 2.6 points in a band. Contracts
  under 5c were priced at 3.5% on average. For the games sampled here, the 95% range puts
  their payout rate anywhere from 2.5% to 3.9%. The games were not chosen at random,
  so that range does not carry over to Kalshi as a whole.
- **The newer games differ.** On the 60 games played since version 1.2, contracts paid out
  +2.0 (+0.7 to +3.3) points more often than the midpoint said, against no measurable gap before.
  The NFL carries it: +3.3 (+0.9 to +5.7) points on 20 games, against +1.1 (-0.2 to +2.4) for the NBA.
  Finding 9 has the full comparison.
- **Is any gap big enough to matter?** One rough yardstick is the average cost of trading in
  each band: the half-spread plus the fee per contract on a 10-contract order. In 5 of
  6 bands the whole range sits inside that cost. In the 80c-and-up band the range reaches
  past it. This compares averages across a band. It says nothing about whether any single
  contract could be traded at a profit.

| Price band | Gap in points (95% range) | Trading cost per contract on a 10-contract order, points | Range inside the cost? |
|---|---|---|---|
| under 5c | -0.3 (-1.0 to +0.5) | 1.6 | yes |
| 5-10c | +0.3 (-0.7 to +1.2) | 2.0 | yes |
| 10-20c | -0.2 (-1.4 to +1.0) | 2.3 | yes |
| 20-50c | -0.2 (-1.6 to +1.2) | 2.7 | yes |
| 50-80c | +0.9 (-0.7 to +2.3) | 3.0 | yes |
| 80c and up | +1.3 (-0.0 to +2.6) | 2.4 | no |

- **Credibility.** The bands from 20c up reach full credibility counted by game. The under-5c
  band has 0.33 of full credibility if contracts were independent and 0.27 by game. The
  5-10c band has 0.60 and 0.45.

The two leagues differ. These league results are exploratory:

| Price band | NFL gap in points (95% range) | NBA gap in points (95% range) |
|---|---|---|
| under 5c | 0.0 (-1.1 to +1.1) | -0.6 (-1.5 to +0.4) |
| 5-10c | +0.7 (-0.7 to +2.2) | -0.4 (-1.5 to +0.9) |
| 10-20c | +0.5 (-1.4 to +2.6) | -0.9 (-2.2 to +0.4) |
| 20-50c | -0.6 (-3.0 to +1.8) | +0.3 (-1.3 to +1.9) |
| 50-80c | +0.5 (-2.8 to +3.4) | +1.2 (-0.3 to +2.7) |
| 80c and up | +1.1 (-2.6 to +4.3) | +1.4 (+0.1 to +2.7) |

- **NFL:** the three bands under 20c are within 0.7 points of the midpoint.
- **NBA:** contracts under 5c paid out 2.7% of the time against 3.3% expected (range
  -1.5 to +0.4 points), on 39 payouts. The 80c-and-up range just excludes zero, one of
  12 league-band comparisons, so chance could produce it.

### 2. What a buyer would have lost was the cost of trading

A buyer pays the ask plus the fee and gets $1 if the contract pays out. The loss per contract
splits exactly into three parts:

    (ask + fee) - payout  =  (ask - midpoint)  +  fee  +  (midpoint - payout)
                              the half-spread              the midpoint being wrong

The half-spread is half the gap between the buy and sell price: what a buyer pays above the
midpoint. It and the fee are known when you buy. Each part below is a share of the money spent
on YES.

![Where a YES buyer's money would have gone](charts/cost_split.png)

| Price band | Average ask | Half-spread | Fee | Midpoint error (95% range) | Return (95% range) |
|---|---|---|---|---|---|
| under 5c | 4.7c | 24.6% | 7.1% | +5.0% (-9.3% to +19.3%) | -36.8% (-50.9% to -22.6%) |
| 5-10c | 8.5c | 15.3% | 6.5% | -2.9% (-13.5% to +7.7%) | -18.9% (-29.2% to -8.1%) |
| 10-20c | 15.8c | 7.7% | 5.7% | +1.3% (-5.7% to +8.3%) | -14.7% (-21.6% to -7.7%) |
| 20-50c | 34.8c | 3.1% | 4.4% | +0.5% (-3.3% to +4.4%) | -7.9% (-11.9% to -4.1%) |
| 50-80c | 66.1c | 2.2% | 2.3% | -1.3% (-3.5% to +1.1%) | -3.2% (-5.5% to -1.0%) |
| 80c and up | 88.2c | 1.9% | 0.8% | -1.5% (-2.9% to +0.0%) | -1.2% (-2.7% to +0.2%) |
| all prices | 38.1c | 3.4% | 2.9% | -0.7% (-2.9% to +1.8%) | -5.6% (-8.2% to -3.4%) |

- **Overall:** of each dollar spent, 3.4% went to the half-spread and 2.9% to the fee. The
  midpoint part was -0.7% (range -2.9% to +1.8%): it cannot be told apart from zero, and it
  leans the buyer's way, because the newer games paid out more than the midpoint said.
- **Longshots cost the most because of the half-spread.** A half-spread of about a cent is
  24.6% of the money spent on a contract under 5c, where the return was -36.8%. At 80c and
  up it was -1.2%.

Longshots by league:

| League | Price band | Half-spread | Fee | Midpoint error (95% range) | Return (95% range) |
|---|---|---|---|---|---|
| NFL | under 5c | 23.7% | 7.1% | +0.2% (-21.7% to +20.9%) | -31.1% (-51.7% to -9.3%) |
| NFL | 5-10c | 14.7% | 6.5% | -8.1% (-24.7% to +7.6%) | -13.1% (-28.8% to +3.1%) |
| NBA | under 5c | 25.8% | 7.2% | +11.8% (-7.5% to +29.4%) | -44.8% (-62.2% to -25.5%) |
| NBA | 5-10c | 16.1% | 6.5% | +4.0% (-9.2% to +15.8%) | -26.5% (-38.3% to -13.7%) |

- **NFL:** the half-spread and fee explain the whole longshot loss. The midpoint part is +0.2%
  under 5c.
- **NBA:** under 5c, the midpoint error is 11.8%, against a half-spread of 25.8%, and its
  range includes zero.
- **NBA half-spreads are wider:** 1.6 cents on average against 1.0 cents in the NFL.

**The cost hurdle.** The half-spread and the fee set a hurdle. To expect to break even, a buyer's
own estimate of the chance would have to sit that far above the midpoint. Across all prices the
hurdle is 2.5 cents a contract, but what matters is its size next to the price. It is
46% of the midpoint under 5c and 3% at 80c and up. A longshot buyer would need to be far
more right than a favourite buyer, before the midpoint error is counted at all.

The last column repeats the hypothetical return as if every contract had been bought at the
midpoint with a resting order, which removes the half-spread and pays the lower maker fee.
Across all prices the return goes from -5.6% to -0.1% (range
-2.8% to +2.3%), 5.5 points better, and the range includes zero. This is a best
case. A resting order may never fill, and it tends to fill when the price is about to move
against the buyer.

| Price band | Contracts | Average midpoint, cents | Half-spread, cents | Fee, cents | Cost hurdle, cents | Hurdle as share of the midpoint | Return at the ask | Return at the midpoint (95% range) |
|---|---|---|---|---|---|---|---|---|
| under 5c | 3,326 | 3.5 | 1.3 | 0.4 | 1.6 | 46% | -36.8% | -10.0% (-30.2% to +10.5%) |
| 5-10c | 5,067 | 7.1 | 1.4 | 0.6 | 2.0 | 28% | -18.9% | +1.3% (-11.9% to +14.5%) |
| 10-20c | 6,477 | 14.5 | 1.3 | 1.0 | 2.3 | 16% | -14.7% | -3.2% (-11.1% to +4.8%) |
| 20-50c | 10,768 | 33.7 | 1.1 | 1.6 | 2.7 | 8% | -7.9% | -1.8% (-6.0% to +2.3%) |
| 50-80c | 8,818 | 64.6 | 1.5 | 1.6 | 3.0 | 5% | -3.2% | +0.7% (-1.8% to +2.9%) |
| 80c and up | 3,904 | 86.5 | 1.7 | 0.8 | 2.4 | 3% | -1.2% | +1.3% (-0.3% to +2.7%) |
| all prices | 38,360 | 36.8 | 1.3 | 1.2 | 2.5 | 7% | -5.6% | -0.1% (-2.8% to +2.3%) |

Both leagues, all scans, fee on a 10-contract order. Because the average midpoint and hurdle are
rounded, the share column is worked out before rounding.

### 3. Kalshi against a curve fitted to sportsbook lines

The second opinion is a curve my app fits to sportsbook lines. For each player and stat it takes
the middle of the sportsbooks' lines and draws a curve around it. That gives a chance of going
over any line, including lines the sportsbooks don't quote. It is my extrapolation from
sportsbook lines, not a sportsbook's own price.

This finding uses only rows priced with curve version 2026-10-05.1, whose widths were set from
earlier seasons: the NFL ones before the first NFL game here and the NBA ones two weeks before
the first NBA game. They were not changed while that version ran, so every game here is one the
curve had not seen. That version, for the record:

- **Yards and points** use a Normal (bell) curve centred on the middle of the sportsbooks' lines.
  Its width is a base plus a share of that middle: passing yards 50 + 0.10 x the middle, rushing
  yards 12 + 0.33 x, receiving yards 12 + 0.40 x, rushing plus receiving yards 16 + 0.28 x, and
  NBA points 4.0 + 0.18 x.
- **Counts** use a count curve whose variance is a multiple of its average: receptions 1.2,
  rebounds 1.4, assists 1.25, three-pointers 1.2, and passing touchdowns 1.
- **Timing.** Kalshi's prices were saved within minutes of the sportsbook lines they are compared with.

These settings come from my private app's code and history. They cannot be checked from this
repository. Finding 5 covers the Log-Normal curve that replaced the Normal one for yards.

**Overall, the two scored almost the same.** The Brier score is the average squared miss between
the chance given and what happened, so lower is better. The range on the difference includes
zero, which means the data cannot separate them. It does not show they are equally accurate.

| Sample | Scans | Contracts | Games | Kalshi midpoint | Book curve | Same chance for all | Kalshi minus book (95% range) |
|---|---|---|---|---|---|---|---|
| NFL + NBA | all | 25,997 | 131 | 0.1537 | 0.1537 | 0.2311 | 0.0000 (-0.0005 to +0.0005) |
| NFL | all | 12,352 | 52 | 0.1546 | 0.1551 | 0.2144 | -0.0005 (-0.0011 to +0.0001) |
| NBA | all | 13,645 | 79 | 0.1529 | 0.1525 | 0.2417 | +0.0004 (-0.0002 to +0.0012) |
| NFL + NBA | within 6 hours of the start | 21,076 | 99 | 0.1528 | 0.1529 | 0.2317 | -0.0001 (-0.0006 to +0.0003) |
| NFL | within 6 hours of the start | 9,324 | 34 | 0.1552 | 0.1556 | 0.2143 | -0.0004 (-0.0011 to +0.0003) |
| NBA | within 6 hours of the start | 11,752 | 65 | 0.1510 | 0.1508 | 0.2413 | +0.0001 (-0.0005 to +0.0007) |
| NFL + NBA | more than 6 hours before | 4,921 | 32 | 0.1575 | 0.1571 | 0.2283 | +0.0004 (-0.0010 to +0.0024) |
| NFL | more than 6 hours before | 3,028 | 18 | 0.1529 | 0.1536 | 0.2144 | -0.0007 (-0.0017 to +0.0006) |
| NBA | more than 6 hours before | 1,893 | 14 | 0.1649 | 0.1629 | 0.2434 | +0.0021 (-0.0010 to +0.0070) |

- **Both leagues, all scans:** 0.1537 for Kalshi and 0.1537 for the curve, against 0.2311 for
  giving every contract the same chance. The range on the difference is -0.0005 to +0.0005.
- **Timing:** the same holds for scans within 6 hours of the start and for earlier ones. NBA
  scores look worse on early scans, but that is 14 games and the range on the difference includes zero.

**Rare outcomes are where the two differ in the NFL.** These are the contracts each source
gave under a 5% chance. The 5% line was chosen after seeing results, so treat this as exploratory.

| League | Source | Contracts | Payouts | Paid out | Expected | Gap in points (95% range) |
|---|---|---|---|---|---|---|
| NFL | Kalshi midpoint | 1,182 | 44 | 3.7% | 3.6% | +0.1 (-1.1 to +1.4) |
| NFL | book curve | 2,471 | 135 | 5.5% | 2.3% | +3.1 (+1.8 to +4.6) |
| NBA | Kalshi midpoint | 893 | 26 | 2.9% | 3.5% | -0.5 (-1.8 to +0.8) |
| NBA | book curve | 855 | 23 | 2.7% | 3.3% | -0.6 (-1.8 to +0.6) |

- **NFL:** events the curve called rare happened 5.5% of the time against 2.3% expected.
  Kalshi's own rare contracts paid out 3.7% against 3.6%.
- **NBA:** neither source's gap can be told apart from zero. The curve's rare outcomes paid out
  2.7% against 3.3%.

Those rows judge each source on its own set of contracts. On the contracts that both sources
gave under 5%, the comparison is like for like:

| League | Contracts | Payouts | Paid out | Kalshi midpoint said | Book curve said | Kalshi gap in points (95% range) | Book curve gap in points (95% range) |
|---|---|---|---|---|---|---|---|
| NFL | 1,130 | 42 | 3.7% | 3.6% | 1.9% | +0.1 (-1.1 to +1.4) | +1.8 (+0.5 to +3.1) |
| NBA | 707 | 17 | 2.4% | 3.3% | 3.2% | -0.9 (-2.0 to +0.4) | -0.8 (-2.0 to +0.5) |

- **NFL:** on the same 1,130 contracts, 3.7% paid out. Kalshi said 3.6% and the curve
  said 1.9%.
- **NBA:** neither gap can be told apart from zero.

The same contracts, grouped by how far the line is from the middle of the sportsbooks' lines
(in typical game-to-game swings of the stat), show where each source drifts:

![Kalshi's midpoint against the book curve](charts/kalshi_vs_book_curve.png)

| League | Line against the books' middle | Contracts | Paid out | Kalshi midpoint said | Book curve said | Kalshi gap in points (95% range) | Book curve gap in points (95% range) |
|---|---|---|---|---|---|---|---|
| NFL | 1+ below | 340 | 85.9% | 87.7% | 88.3% | -1.8 (-7.6 to +3.5) | -2.5 (-8.4 to +2.9) |
| NFL | 0-1 below | 3,162 | 62.7% | 65.7% | 65.9% | -2.9 (-6.4 to +0.4) | -3.1 (-6.7 to +0.2) |
| NFL | 0-1 above | 3,873 | 29.0% | 30.9% | 31.1% | -1.9 (-4.7 to +1.1) | -2.0 (-4.8 to +0.9) |
| NFL | 1-2 above | 3,440 | 10.6% | 10.3% | 8.1% | +0.4 (-1.3 to +2.4) | +2.6 (+0.9 to +4.6) |
| NFL | 2+ above | 1,537 | 5.0% | 4.6% | 1.5% | +0.4 (-1.2 to +2.0) | +3.5 (+2.0 to +5.2) |
| NBA | 1+ below | 1,454 | 90.4% | 87.1% | 90.8% | +3.3 (+1.6 to +5.0) | -0.3 (-1.9 to +1.0) |
| NBA | 0-1 below | 4,321 | 65.5% | 64.7% | 66.1% | +0.8 (-0.9 to +2.6) | -0.6 (-2.3 to +1.2) |
| NBA | 0-1 above | 4,465 | 27.1% | 27.6% | 29.4% | -0.5 (-2.3 to +1.5) | -2.3 (-4.1 to -0.4) |
| NBA | 1-2 above | 2,900 | 7.2% | 8.6% | 9.5% | -1.4 (-2.5 to -0.3) | -2.3 (-3.3 to -1.2) |
| NBA | 2+ above | 505 | 2.2% | 3.5% | 2.7% | -1.3 (-2.5 to +0.1) | -0.6 (-1.7 to +0.8) |

- **NFL, 2+ swings above the middle:** 5.0% paid out. Kalshi said 4.6% and the curve said
  1.5%. In this sample the curve gave these outcomes too low a chance, and Kalshi's midpoint was
  closer to what happened.
- **NBA, 0-2 swings above the middle:** both sources gave these too high a chance, the curve
  more so.
- **NBA, 1+ swings below the middle:** Kalshi's midpoint was too low. Wide NBA spreads may pull
  the midpoint down there, but this study does not test that.

### 4. Sportsbook overs: the NFL lean did not last, except in rushing yards

The sportsbooks' own prices get the same test. For each prop, the app takes each book's over and
under odds at the consensus line, removes the book's margin, and takes the middle across books.
Of the props the books gave about a 50% chance of going over, about half should have.

| League | Stat | Props | Games | Over hit | Books said | Gap in points (95% range) |
|---|---|---|---|---|---|---|
| NFL | All stats | 3,168 | 90 | 47.9% | 49.5% | -1.5 (-3.9 to +0.8) |
| NFL | Passing touchdowns | 147 | 74 | 49.7% | 48.5% | +1.2 (-8.1 to +9.8) |
| NFL | Passing yards | 180 | 90 | 56.7% | 50.0% | +6.6 (-1.1 to +14.4) |
| NFL | Receiving yards | 1,057 | 90 | 48.3% | 50.0% | -1.7 (-4.6 to +1.3) |
| NFL | Receptions | 1,045 | 89 | 48.8% | 48.6% | +0.3 (-2.9 to +3.4) |
| NFL | Rushing + receiving yards | 209 | 72 | 45.9% | 49.9% | -4.0 (-9.8 to +1.4) |
| NFL | Rushing yards | 530 | 90 | 42.8% | 50.0% | -7.1 (-10.7 to -3.6) |
| NBA | All stats | 5,700 | 121 | 48.3% | 49.1% | -0.8 (-2.3 to +0.7) |
| NBA | Assists | 1,260 | 121 | 48.1% | 49.2% | -1.1 (-3.8 to +1.7) |
| NBA | Points | 1,611 | 121 | 48.1% | 49.9% | -1.8 (-4.1 to +0.4) |
| NBA | Rebounds | 1,514 | 121 | 48.9% | 49.0% | 0.0 (-2.7 to +2.4) |
| NBA | Threes | 1,315 | 121 | 48.1% | 48.0% | +0.1 (-2.5 to +2.6) |

- **NFL:** across 3,168 props from 90 games, the over hit -1.5 points against the books'
  chance (range -3.9 to +0.8), so the league as a whole can no longer be told apart from zero.
  Version 1.2's games gave -3.4 (-6.0 to -0.7); the 20 NFL games since gave +4.1 (-0.1 to +8.4).
- **Rushing yards still lean under:** -7.1 (range -10.7 to -3.6) on 530 props,
  the one stat whose range still excludes zero. On the later games alone it was
  -3.2 (-11.3 to +3.7), the same sign but not separable from zero.
- **NBA:** -0.8 points overall (range -2.3 to +0.7). Points overs, which version 1.2
  flagged, are now -1.8 (range -4.1 to +0.4) on 1,611 props.
- **How much to trust it.** Ten stat-level comparisons were made, so one or two could exclude
  zero by chance. Rushing yards would survive a strict correction for that (splitting the 5%
  error rate across all the comparisons).

### 5. The Normal curve was too thin in the NFL's right tail; the Log-Normal curve that replaced it, on live prices

Finding 3 showed the curve giving NFL lines far above the middle too low a chance. On NFL yards
lines 2 or more swings above the middle, the table compares the Normal curve the early data was
priced with, a Log-Normal curve worked out from the same middle and swing, and Kalshi's
midpoint. A Log-Normal curve has a fatter right tail, as yards do: a player can have a huge
game but cannot go below zero.

| Source | Contracts | Games | Paid out | Source said | Gap in points (95% range) |
|---|---|---|---|---|---|
| Normal book curve | 1,123 | 51 | 5.6% | 1.0% | +4.6 (+2.7 to +6.6) |
| Log-Normal curve | 1,123 | 51 | 5.6% | 6.9% | -1.3 (-3.1 to +0.8) |
| Kalshi midpoint | 1,123 | 51 | 5.6% | 5.2% | +0.4 (-1.5 to +2.5) |

- **On 1,123 contracts, 5.6% paid out.** The Normal curve said 1.0%, the Log-Normal curve
  6.9% and Kalshi's midpoint 5.2%. This check was run after the problem was seen, on the
  same data. The app moved yards to the Log-Normal curve on 23 November, and the live prices
  since are its real test.

**The live test.** The app has priced NFL yards on the Log-Normal curve since 23 November. The
table below sets the yards contracts priced on each curve side by side. They are different games
(20 for the new curve), so this shows how each curve did where it was used, not the two curves
on the same contracts.

| Curve | Line against the books' middle | Contracts | Games | Paid out | Kalshi midpoint said | Curve said | Kalshi gap in points (95% range) | Curve gap in points (95% range) |
|---|---|---|---|---|---|---|---|---|
| Normal (to 22 November) | 1+ below | 134 | 50 | 87.3% | 87.1% | 86.4% | +0.2 (-6.8 to +6.3) | +0.9 (-6.2 to +6.9) |
| Normal (to 22 November) | 0-1 below | 2,198 | 52 | 63.1% | 66.5% | 66.5% | -3.4 (-7.0 to +0.1) | -3.4 (-7.1 to +0.1) |
| Normal (to 22 November) | 0-1 above | 2,744 | 52 | 29.8% | 32.2% | 32.0% | -2.4 (-5.2 to +0.6) | -2.2 (-5.0 to +0.8) |
| Normal (to 22 November) | 1-2 above | 2,377 | 52 | 11.7% | 11.3% | 7.8% | +0.4 (-1.5 to +2.7) | +3.9 (+1.9 to +6.2) |
| Normal (to 22 November) | 2+ above | 1,123 | 51 | 5.6% | 5.2% | 1.0% | +0.4 (-1.5 to +2.5) | +4.6 (+2.7 to +6.6) |
| Log-Normal (from 23 November) | 1+ below | 62 | 18 | 95.2% | 87.1% | 95.3% | +8.1 (+2.2 to +12.7) | -0.2 (-5.5 to +4.2) |
| Log-Normal (from 23 November) | 0-1 below | 1,064 | 20 | 73.2% | 66.2% | 72.0% | +7.0 (+3.2 to +10.8) | +1.2 (-2.6 to +5.1) |
| Log-Normal (from 23 November) | 0-1 above | 1,328 | 20 | 35.7% | 33.0% | 33.2% | +2.7 (-1.0 to +6.2) | +2.5 (-1.3 to +6.1) |
| Log-Normal (from 23 November) | 1-2 above | 1,039 | 20 | 11.8% | 11.4% | 13.4% | +0.4 (-2.0 to +3.1) | -1.5 (-4.0 to +1.1) |
| Log-Normal (from 23 November) | 2+ above | 523 | 20 | 4.6% | 4.8% | 6.8% | -0.2 (-2.3 to +2.3) | -2.2 (-4.3 to +0.1) |

- **The far tail is fixed.** On the 523 live contracts 2+ swings above the middle,
  4.6% paid out. The curve said 6.8%, a gap of -2.2 (-4.3 to +0.1) points, and Kalshi said
  4.8%. The Normal curve had missed by +4.6 (+2.7 to +6.6) on the earlier games.
- **Below the middle, the new curve and Kalshi now disagree.** On lines 0-1 swings below the
  middle the curve said 72.0% and Kalshi 66.2%; 73.2% paid out, a Kalshi gap of
  +7.0 (+3.2 to +10.8) points. On the earlier games, with the Normal curve, both said
  66.5% and 63.1% paid out.
- **Why that matters for the buying rules.** A gap that large below the middle is where the
  app's rules now find their edges, so since 23 November almost every NFL buy has been an over
  (finding 6). The curve looked right there in these weeks, but these were also the weeks when
  NFL overs ran high against the sportsbooks (finding 4). The data cannot yet say whether the
  curve is right or the weeks were unusual.

### 6. Buying rules: the version 1.2 lead failed, and the main paper trial is borderline

The app was built to test whether the gap between Kalshi's price and the sportsbooks' chance
could pay. Each rule below was tried on the whole Kalshi record after the fact, so the returns
are in-sample: the rules were found by looking at the version 1.2 data, which is part of this
table. NFL games from 23 November are scored with the new curve's chances.

| League | Rule | Buys | Games | Average price | Books said | Paid out | Return (95% range) |
|---|---|---|---|---|---|---|---|
| NFL | Any edge after the fee, within 1 swing, both sides | 3,117 | 71 | 52.9c | 56.5% | 56.0% | +3.2% (+0.1% to +6.2%) |
| NFL | Edge over 3%, within 1 swing, both sides | 1,410 | 69 | 51.7c | 57.2% | 57.1% | +7.8% (+3.4% to +12.5%) |
| NFL | Edge over 3%, within 1 swing, overs | 1,006 | 66 | 54.1c | 60.2% | 59.1% | +6.6% (+1.1% to +12.7%) |
| NFL | Edge over 3%, within 1 swing, unders | 404 | 57 | 45.9c | 49.8% | 52.4% | +11.1% (+0.6% to +21.5%) |
| NFL | Edge over 3%, within 1 swing, rushing-yards unders | 84 | 34 | 32.8c | 36.0% | 48.8% | +43.8% (+13.8% to +78.5%) |
| NBA | Any edge after the fee, within 1 swing, both sides | 2,820 | 111 | 36.2c | 38.6% | 33.9% | -9.6% (-14.4% to -4.9%) |
| NBA | Edge over 3%, within 1 swing, both sides | 1,161 | 111 | 25.4c | 28.4% | 23.5% | -11.7% (-22.1% to -2.0%) |
| NBA | Edge over 3%, within 1 swing, overs | 940 | 108 | 26.2c | 29.2% | 24.1% | -12.2% (-24.3% to -0.9%) |
| NBA | Edge over 3%, within 1 swing, unders | 221 | 77 | 21.9c | 24.9% | 20.9% | -9.2% (-33.1% to +17.8%) |
| NFL | Every YES at 15c or less | 6,636 | 72 | 8.4c | 6.3% | 7.8% | -13.3% (-27.4% to +1.0%) |
| NBA | Every YES at 15c or less | 5,423 | 113 | 8.8c | 8.3% | 6.6% | -29.5% (-37.3% to -21.6%) |

- **On the whole record, NFL rules still look positive** (+7.8%, range +3.4% to +12.5%, on
  1,410 buys from 69 games, both sides), but most of the version 1.2 games are in it.
- **On the later games alone, the version 1.2 lead failed.** NFL unders at an edge over 3%, which
  returned +13.9% (+3.1% to +23.9%) on version 1.2's games, returned -14.5% (-39.8% to +14.4%) on 28 later buys from
  11 games. The new curve rarely finds an under worth buying (finding 5), so there were few.
  Both sides together returned +5.2% (+0.1% to +10.4%) on 812 later buys, nearly all overs.
- **Still ruled out: NBA overs and cheap longshots.** NBA overs at an edge over 3% returned
  -12.2% (range -24.3% to -0.9%) on 940 buys, and -4.8% (-27.2% to +20.7%) on the later games.
  Every NBA YES at 15c or less returned -29.5% (range -37.3% to -21.6%) on 5,423
  contracts, and -15.0% (-26.8% to -2.8%) on the later games. NFL longshots returned -13.3% (range
  -27.4% to +1.0%). Finding 2 explains most of it: the half-spread and fee on a cheap contract.

**Out of sample: the paper trials.** These rules were frozen on their start dates, and only later
prices count. Each order buys up to 10 contracts at the ask.

| Trial | Rule | Since | Buys | Games | Overs | Return (95% range) |
|---|---|---|---|---|---|---|
| kalshi-edge-3 | NFL, either side, edge over 3% after the taker fee, within 1 swing of the books' middle | 2026-11-10 | 848 | 23 | 92% | +5.2% (+0.0% to +10.9%) |
| kalshi-rush-unders | The same, rushing-yards unders only | 2026-11-10 | 12 | 4 | 0% | +65.8% (too few games for a range) |
| kalshi-nfl-unders-maker | NFL unders, edge over 3% at the maker fee, within 1 swing | 2026-11-23 | 92 | 20 | 0% | -14.9% (-31.8% to +3.0%) |
| kalshi-nfl-skewed-2sd | NFL, either side, edge over 3% after the taker fee, within 2 swings (Log-Normal yards curve) | 2026-11-23 | 1,429 | 20 | 98% | +3.0% (-3.3% to +9.6%) |

- **The main trial is up, and its range only just clears zero:** +5.2% (range
  +0.0% to +10.9%, where the low end rounds to zero) on 848 buys from 23 games. It has
  passed the number of buys it was meant to collect before being judged. 92% of its buys were
  overs, in the weeks NFL overs ran high against both markets (finding 9), and it began on the old
  curve and has run on the new one since 23 November, so it no longer tests quite the rule it
  started with. A range this close to zero, on 23 games, is not proof.
- **The maker-fee unders trial is down:** -14.9% (range -31.8% to +3.0%) on
  92 buys from 20 games. It prices each order at the ask with the lower
  maker fee, a mix no real order gets: a resting order pays less than the ask but may never fill.
- **The two-swing trial on the new curve** returned +3.0% (range -3.3% to +9.6%) on
  1,429 buys, 98% of them overs. The rushing-yards unders trial has only 12 buys
  from 4 games, none since the curve changed.
- **Many buys, few games.** The trials' buys come from 20 to 23 NFL games, and a game's
  contracts win or lose together, so the ranges are wide.

### 7. Pick'em lines and the old projection model

The app also logged Underdog and PrizePicks lines and the old projection model's chance for each
prop. Each pick takes the side the sportsbooks favour at the pick'em line.

| League | Group | Picks | Games | Hit | Books said | Gap in points (95% range) |
|---|---|---|---|---|---|---|
| NFL | Every pick | 3,900 | 90 | 49.9% | 51.1% | -1.2 (-3.1 to +0.6) |
| NFL | Books rated 54%+ | 89 | 51 | 47.2% | 55.9% | -8.7 (-18.2 to +1.1) |
| NFL | PrizePicks whole-number receptions below the books' line, over favoured | 91 | 55 | 38.5% | 52.7% | -14.2 (-25.5 to -3.1) |
| NFL | Fresh scans, model agrees | 1,094 | 55 | 50.4% | 51.2% | -0.8 (-4.4 to +2.9) |
| NFL | Fresh scans, model disagrees | 1,383 | 55 | 51.1% | 51.1% | 0.0 (-3.3 to +3.2) |
| NBA | Every pick | 4,619 | 121 | 51.8% | 51.5% | +0.3 (-1.4 to +2.1) |
| NBA | Books rated 54%+ | 100 | 61 | 52.0% | 55.2% | -3.2 (-12.7 to +6.2) |

| League | Props | Games | Brier, model | Brier, sportsbooks | Model minus books (95% range) |
|---|---|---|---|---|---|
| NFL | 2,961 | 90 | 0.270 | 0.247 | +0.023 (+0.017 to +0.030) |

- **Picks the books rated 54%+ did not hit 54%.** 47.2% on 89 NFL picks and 52.0% on
  100 NBA picks. Both samples are small, so neither result is precise, but neither supports the rating.
- **PrizePicks whole-number receptions lines set below the books' line** looked like free overs.
  The over hit 38.5% against 52.7% expected on 91 picks.
- **The old projection model scored worse than the sportsbooks**: a Brier score of
  0.270 against 0.247 on the same NFL props, and worse still on the later games
  (+0.030 (+0.018 to +0.042) difference). It was taken out of the app's decisions in version 1.2. As a
  tie-breaker it added nothing: on 2,477 fresh picks, those it agreed with hit 50.4%
  and those it disagreed with 51.1%.

### 8. Closing prices: Kalshi's NFL prices drifted toward the books

From 1 December the app saves Kalshi's midpoint again in the last 15 minutes before the start.
That shows whether the price moved after the app saw it, and which way. This check was added
after seeing the data, it covers few games, and the books' chance here is the new curve's.

| League | Contracts | Games | First game | Brier, books' curve | Brier, Kalshi at the scan | Brier, Kalshi at the close | Kalshi at the scan minus books (95% range) | Moves after a disagreement | Moved toward the books (95% range) |
|---|---|---|---|---|---|---|---|---|---|
| NFL | 2,598 | 9 | 2026-12-03 | 0.1423 | 0.1433 | 0.1427 | +0.0010 (-0.0004 to +0.0024) | 395 | 67.1% (60.6% to 73.1%) |
| NBA | 5,026 | 26 | 2026-12-01 | 0.1553 | 0.1547 | 0.1545 | -0.0006 (-0.0011 to -0.0001) | 258 | 50.4% (41.1% to 58.7%) |

- **NFL:** where the books' chance and Kalshi's midpoint differed by more than 3 cents and
  Kalshi's price then moved, it moved toward the books 67.1% of the time (range
  60.6% to 73.1%) on 395 moves. That fits the books leading Kalshi, but it is
  9 games.
- **NBA:** 50.4% (range 41.1% to 58.7%) on 258 moves, no better than a coin flip, and
  Kalshi's midpoint at the scan scored slightly better than the books' curve: a Brier
  difference of -0.0006 (-0.0011 to -0.0001). In the NBA a gap between the two looks more like the curve's
  error than a slow Kalshi price, which fits the NBA rules losing in finding 6.

### 9. Version 1.2's findings on the games played since

Each version 1.2 finding, worked out again on the games version 1.2 used and on every game
played after them. Version 1.2 never saw the later games, so they test it. Rules are scored as
the app ran them, so later NFL games use the new curve.

| Claim | Version 1.2 games | Later games | Later sample | Verdict |
|---|---|---|---|---|
| Kalshi: paid out minus the midpoint, all contracts | -0.7 (-1.8 to +0.6) | +2.0 (+0.7 to +3.3) | 13,457 contracts, 60 games | a gap appeared (range excludes zero) |
| NFL Kalshi: paid out minus the midpoint | -1.2 (-3.3 to +0.9) | +3.3 (+0.9 to +5.7) | 5,736 contracts, 20 games | a gap appeared (range excludes zero) |
| NBA Kalshi: paid out minus the midpoint | -0.1 (-1.5 to +1.2) | +1.1 (-0.2 to +2.4) | 7,721 contracts, 40 games | still no measurable gap |
| Return from buying YES on every contract at the ask | -8.8% (-11.7% to -5.6%) | +0.2% (-3.1% to +3.5%) | 13,457 contracts, 60 games | opposite sign (range includes zero) |
| NFL props: over hit minus the books' chance | -3.4 (-6.0 to -0.7) | +4.1 (-0.1 to +8.4) | 793 props, 20 games | opposite sign (range includes zero) |
| NFL rushing-yards props: over hit minus the books' chance | -8.3 (-12.3 to -4.3) | -3.2 (-11.3 to +3.7) | 123 props, 20 games | same sign (range includes zero) |
| NBA points props: over hit minus the books' chance | -3.1 (-5.7 to -0.4) | +0.6 (-3.1 to +4.4) | 548 props, 40 games | opposite sign (range includes zero) |
| NFL rule: edge over 3%, within 1 swing, both sides | +13.3% (+4.3% to +22.6%) | +5.2% (+0.1% to +10.4%) | 812 buys, 20 games | held (range excludes zero) |
| NFL rule: the same, unders only | +13.9% (+3.1% to +23.9%) | -14.5% (-39.8% to +14.4%) | 28 buys, 11 games | opposite sign (range includes zero) |
| NFL rule: the same, rushing-yards unders only | +44.1% (+13.9% to +78.2%) | +32.7% | 1 buy, 1 game | too few later games |
| NBA rule: edge over 3%, within 1 swing, overs | -15.2% (-28.8% to -1.5%) | -4.8% (-27.2% to +20.7%) | 315 buys, 39 games | same sign (range includes zero) |
| NBA: every YES at 15c or less | -38.4% (-48.2% to -28.0%) | -15.0% (-26.8% to -2.8%) | 2,142 buys, 40 games | held (range excludes zero) |
| Old projection model minus the books (Brier) | +0.021 (+0.013 to +0.029) | +0.030 (+0.018 to +0.042) | 759 props, 20 games | held (range excludes zero) |

- **Held:** NBA longshots lost money, the old projection model scored worse than the books, and
  the NFL rule on both sides made money, though on the later games it was nearly all overs on
  the new curve.
- **Did not hold:** NFL overs priced too high, NBA points overs priced too high, the NFL unders
  rule, and the big loss from buying every YES at the ask, which came out at +0.2% (-3.1% to +3.5%) on the
  later games. None of these reversals is clear of zero on its own.
- **Same direction, not clear of zero:** rushing-yards overs priced too high, and NBA overs at an
  edge losing money.
- **New:** a gap between Kalshi's midpoint and outcomes in the later NFL games.
- **One cause behind several rows.** Overs and YES contracts paid out more than both markets
  priced in the later NFL games. That one run moves the overs rows, the Kalshi gap, the YES
  return and the rules at once, so the rows are not independent checks. With most of the later
  NFL games from two weeks in December, this may be a run of games rather than a change in
  how the markets price.

## Robustness checks

**Does one game drive a result?** Each headline Kalshi result was worked out again with every
game dropped in turn. The table shows the lowest and highest value that gives.

| Result | Games | Full sample | Lowest with one game dropped | Highest with one game dropped |
|---|---|---|---|---|
| Return from buying YES, all prices, both leagues | 185 | -5.6% | -6.1% | -5.3% |
| Return from buying YES under 5c, both leagues | 183 | -36.8% | -39.2% | -36.0% |
| Midpoint error as a share of money spent, both leagues | 185 | -0.7% | -1.1% | -0.3% |
| NBA under 5c: actual minus expected (points) | 112 | -0.6 | -0.8 | -0.5 |
| NFL contracts the book curve gave under 5%: actual minus expected (points) | 51 | +3.1 | +2.8 | +3.3 |
| Brier score, Kalshi minus book curve, both leagues (Brier) | 131 | 0.0000 | -0.0001 | 0.0000 |

- **No single game drives any of them.** The overall return stays in the range
  -6.1% to -5.3%, and the return under 5c in -39.2% to -36.0%.
- **The two league results keep their sign.** The NBA under-5c gap stays in -0.8 to -0.5 points
  and the NFL book-curve gap in +2.8 to +3.3 points. This does not make them proven: the 95%
  ranges in the findings above are the measure of that.

**Does it matter that some players have more contracts?** The main results count each contract
once. Here each player-game, then each game, gets equal weight instead.

| Result | Each contract counted once | Each player-game equal | Each game equal |
|---|---|---|---|
| Return from buying YES, all prices | -5.6% | -5.2% | -5.9% |
| Midpoint error as a share of money spent, all prices | -0.7% | -1.5% | -1.0% |
| Actual minus expected, all contracts (points) | +0.3 | +0.6 | +0.4 |
| Actual minus expected, under 5c (points) | -0.3 | -0.5 | -0.3 |

- **The return barely moves:** -5.2% with each player-game equal and -5.9% with
  each game equal.
- **The midpoint error stays small and on the buyer's side** under either equal weighting.

**Does the order size change the return?** Kalshi rounds the fee up to the next cent on the whole
order, so small orders pay more fee per contract.

| Price band | No fee | 100 contracts | 10 contracts | 1 contract |
|---|---|---|---|---|
| under 5c | -31.9% | -36.2% | -36.8% | -43.8% |
| 5-10c | -13.2% | -18.5% | -18.9% | -22.4% |
| 10-20c | -9.5% | -14.5% | -14.7% | -16.5% |
| 20-50c | -3.8% | -7.8% | -7.9% | -9.0% |
| 50-80c | -0.9% | -3.1% | -3.2% | -3.8% |
| 80c and up | -0.4% | -1.2% | -1.2% | -1.6% |
| all prices | -2.8% | -5.5% | -5.6% | -6.6% |

- **Under 5c:** -31.9% with no fee, -36.2% on a 100-contract order and
  -43.8% on a single contract.
- **These are prices on screen, not fills.** The study cannot say how many contracts could have
  been bought at the ask, except in the paper trials, which use the size on offer.

## The app behind the data

The data comes from a private app I built and run on my own computer. Its code is not in this
repository. Its pricing changed on 23 November 2026 (version 2026-11-23.1), partly because of
the version 1.2 findings, and the rows priced since are counted in the data checks.

- **Pricing.** Power de-vig instead of proportional, a weighted median across books that gives
  more weight to FanDuel, DraftKings, BetOnline.ag and Bovada, a Log-Normal curve for NFL yards,
  Kalshi's maker fee, and the best YES bid saved with each Kalshi price.
- **Record.** Kalshi's closing mid-prices are saved in the 15 minutes before the start (finding
  8). Each row's time is when the sportsbook odds were fetched, so stale odds can't look fresh.
  From 14 December the app logs every scan with its date and tries to scan every game, skipping
  some by a fixed random draw when its monthly data allowance runs short.
- **Fixes.** Alternate pick'em lines no longer overwrite each other, part-way Kalshi settlements
  are scored at their value, and file writes are safe when a scan and a grading pass overlap.
- **Guardrails for any future automation.** Orders are recorded in dry-run mode by default, with
  a 5-minute freshness check on the odds, a guard against placing the same order twice, caps per
  player, game and day, and a kill switch that stays on unless it is explicitly turned off. No real
  order has been placed.
- **Tests.** The app's own 64 offline tests pass.

## Limits

- **Small sample.** About 11 weeks of one season: 185 games with Kalshi prices and
  211 with props. Only the price bands from 20c up reach full credibility.
- **Chosen games.** The games are the ones I scanned, not a random sample.
- **Many comparisons.** With two leagues, several bands, ten stats and many buying rules, some
  ranges will exclude zero by chance. Treat single-league, single-stat and single-rule results as
  exploratory.
- **In-sample rules.** Every buying rule in finding 6 was found by looking at the version 1.2
  data. The paper trials and the later games are out of sample, but both rest on the same 20 or
  so NFL games, almost all from December.
- **Confounded changes.** The app's new curve, the paper trials and a run of NFL overs all fall
  in the same weeks, so their effects cannot be told apart.
- **Not registered in advance.** Apart from the paper trials, many choices were made after seeing
  results; the section above lists them.
- **Quotes on both sides only.** 380 contracts with no price to sell YES are left out, and most
  are longshots.
- **Hypothetical returns.** Returns are at quoted asks with an assumed order size. They are not
  trades, and real fills could be worse.
- **Not reproducible from this repository.** The historical numbers depend on raw data and a
  collection app that are not published.
- **The midpoint depends on the quotes.** Where spreads are wide, the midpoint is a rough
  estimate of the market's view.
- **Resampling is by game.** It does not allow for links between games, such as one player
  appearing in several, or several games played on the same weekend.
- **The book curve is mine.** Its misses on rare outcomes say more about the curve than about
  sportsbooks, and how it was built cannot be checked from this repository.

## What I learned

- **Counting rows overstates what you know.** Treating 38,360 contracts as independent would have
  made every range too narrow. Resampling by game gave standard errors 1.1 to 2.0 times
  larger.
- **"No gap found" is not "no gap".** No band's range excludes zero across the whole record, but
  the ranges still allow a gap of up to 2.6 points, and the newer games showed one.
- **Look at the known costs before blaming the price.** The half-spread and the fee came to more
  than the whole hypothetical loss. The part that depends on the price being wrong cannot be told
  apart from zero.
- **A finding needs games it has not seen.** Version 1.2's overs finding and its best buying rule
  both looked solid on its own data and failed on the next month of games.
- **One cause can move many results.** A run of NFL overs moved the overs check, the Kalshi gap,
  the YES return and the buying rules together. Rows that agree are not always independent evidence.
- **Fix the model where the data says it breaks, then watch the fix.** The Log-Normal curve
  closed the far-tail miss on live prices, but it also changed which side the buying rules
  pick.
- **Small rules move small numbers.** Fee rounding alone moves the under-5c return from
  -36.2% on a 100-contract order to -43.8% on a single contract, so the order size had to
  be stated and tested.
- **Let a test guard the write-up.** A test fails if any headline number or table row in this
  README differs from what the script wrote.

## Run it

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/python -m pytest
    .venv/bin/python study.py PATH/kalshi_record.csv PATH/nba_kalshi_record.csv \
        --nfl-props PATH/predictions.csv --nba-props PATH/nba_predictions.csv

To try it without real data, run it on the made-up sample files. The numbers that come out
mean nothing; they only show the script works end to end.

    .venv/bin/python study.py sample_data/nfl_sample.csv sample_data/nba_sample.csv \
        --nfl-props sample_data/nfl_props_sample.csv --nba-props sample_data/nba_props_sample.csv \
        --out demo_output

The tests run on made-up data and need no real data. The Kalshi files need these columns:
`event_id`, `player`, `game_time`, `logged_at`, `yes_ask`, `no_ask`, `result` (`yes`, `no` or
`scalar`), `books_over`, `line`, `middle` and `distance`; `ticker`, `model_version`,
`books_under`, `settlement`, `close_yes_mid` and the `_size` columns are used when present. The
prop files are optional and need the columns listed in `record_checks.PROPS_COLUMNS`. Without
them, findings 4 and 7 and the prop rows of finding 9 are skipped.

To rebuild the results page from the tables in `output/`:

    .venv/bin/python make_dashboard.py

## What's here

- `study.py`: the entry script and the Kalshi analysis. It prints every table and writes the files below.
- `record_checks.py`: the sportsbook props, pick'em lines, projection model, buying rules, paper
  trials, both curve checks, the closing-price check and the held-out comparison, called by
  `study.py`.
- `tests/`: tests for each calculation on made-up data, a test that runs the whole study on the
  sample data, and a test that the headline numbers and table rows the script writes appear in
  this README. That last test catches a README that has drifted from the output. It does not
  prove the numbers are right: that rests on the calculation tests and on the input checks.
- `.github/workflows/tests.yml`: runs the tests on GitHub on every push.
- `output/`: the tables of results as CSV, plus `key_numbers.json` and `tables.md`, which this
  README and the PDF are filled from, and `data_quality.csv`, the record of what was read.
- `charts/`: the three charts.
- `sample_data/`: made-up data in the same layout as the real data, and the script that makes it.
- `one_page_summary.pdf`: the one-page version, written by the script.
- `make_dashboard.py` and `docs/index.html`: the script that builds the interactive results page
  from the tables in `output/`, and the page itself. The data is built into the page.
- `CITATION.cff` and `LICENSE`: how to cite the study, and the MIT licence for the code.

## Version history

- **1.3.0 (20 December 2026).** Every game recorded up to 20 December: 185 games with Kalshi
  prices and 38,360 contracts. Adds the check of each version 1.2 finding on the games played since,
  the live test of the Log-Normal curve, and the closing-price check. Version 1.2's NFL overs
  finding and its leading buying rule did not hold on the newer games.
- **1.2.0 (23 November 2026).** 125 games and 24,903 contracts, to 19 November. Added the
  sportsbook props, pick'em lines, the projection model, the buying rules and paper trials, and
  the far-tail check; the midpoint scenario switched to Kalshi's maker fee. Earlier tables are in the
  [releases](https://github.com/HarrisonHong21/kalshi-actual-vs-expected/releases).
- **1.1.0 (15 November 2026).** 107 games, to 12 November.
- **1.0.0 (12 November 2026).** 88 games, to 9 November.

## How to cite

Hong, Harrison (2026). *Do Kalshi prices match what happened? An actual-versus-expected study of
prediction-market prices* (version 1.3.0). Zenodo. https://doi.org/10.5281/zenodo.24177577

That DOI always points to the latest archived version. The code is at
https://github.com/HarrisonHong21/kalshi-actual-vs-expected.

GitHub's "Cite this repository" button gives the same citation in BibTeX and APA form, from
[CITATION.cff](CITATION.cff).

## Licence

The code is under the [MIT licence](LICENSE). The raw data is not included or licensed here.
