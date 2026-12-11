# Does live music bring nearby regulars in?

The survey found a segment that says it wants live music. The test checks whether that type of guest actually shows up, and whether the additional business covers the cost. All counts and prices below are invented.

## Set up a fair comparison

1. **Pair comparable dates** before looking at outcomes. Match weekday, time, season and capacity. Keep prices, menu, staffing and promotional spend comparable. Record holidays, weather and unusual events; decide exclusions up front.
2. **Randomly put music on one date in each pair.** The other is business as usual. If the choice is music versus trivia, use trivia as the comparison. Changing the advertising channel as well would test music plus promotion, not music alone.
3. **Count nearby weekly visitors per night.** Use the same voluntary, non-identifying check on both nights: “Typical one-way trip of 15 minutes or less by your usual travel mode?” and “Visit a brewery at least weekly?” Count a guest once per night; report unclassified guests separately. Weekly visits to any brewery define a nearby prospect, not a returning Squidward’s guest. Ask separately whether the person has visited this taproom before, and track return visits independently. Use one show to check logistics; estimate lift across multiple randomly assigned matched nights. Don't use target share alone: it can rise even as the number of target guests falls.
4. **Predeclare the null, effect, and decision.** The sharp null is that assigning music changes no night's count of nearby weekly visitors. Here the primary statistic is mean paired lift; the directional test was chosen in advance. Size a real pilot for the smallest worthwhile lift and expected night-to-night variation. Eight pairs here only illustrate the math. Avoid spillover between dates and read results after the planned test.
5. **Check who moved and what it cost.** To claim the lift was larger for nearby regulars than for others, predefine a direct comparison of changes on a sensible per-segment scale. Significance in one group but not the other does not establish that difference. Track total visits, contribution margin and practical downsides such as noise.

## Worked result

![Each pair shows the count difference for nearby weekly visitors on music versus usual nights](../figures/squidwards-music-pilot-pairs.svg)

- **Attendance:** The eight paired differences were +8, +7, +5, +3, +4, 0, +12 and −1 nearby weekly guests. Mean lift: **4.75** per show night.
- **Null comparison:** Under the sharp null, switching the music assignment within each pair flips that pair's sign. **4 of 256** permitted assignments give at least the observed lift; one-sided exact p = **0.016**. A zero-difference pair still has two possible assignments. The assigned unit is the night, not each guest.
- **Business:** Total attendance rose by **14 guests** per show night. At an illustrative **$8** contribution per incremental guest and **$240** show cost, break-even is **30** extra guests. Estimated incremental margin is **−$128 per show night**. This is an attendance signal, not a reason to book a series at that price. Track actual spending and variable costs in a real pilot.

[Paired counts](../assets/squidwards-music-pilot-pairs.csv) · [Computed results](../assets/squidwards-music-pilot-results.json)

```bash
python3 scripts/squidwards_music_pilot.py --out-dir build/squidwards-music-pilot
```
