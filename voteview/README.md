Voteview is a project at the University of California, Los Angeles. It has every recorded vote in the US Congress since 1789. From who votes with whom, a method called DW-NOMINATE puts each member on a line from left to right. It is the usual way to measure how divided Congress is. These are our averages by party, from 1879 on.

![The data page of Voteview](screenshot.png)

*Screenshot of [voteview.com](https://voteview.com/data), taken 23 Dec 2026.*

## What it's good for

- When did the parties pull apart, and which moved more?
- Since when have the parties not overlapped at all?

## Getting the data

- Hosted here: [the gap by Congress](data/gap-by-congress.csv) and [the position of each party](data/party-positions.csv).
- At the source: [voteview.com](https://voteview.com/data), with a score for nearly every member, and every vote since 1789. We did not copy the full files.
- Licence: the site names none. It lets anyone download the data and asks you to cite it: Lewis, Jeffrey B., Keith Poole, Howard Rosenthal, Adam Boche, Aaron Rudkin, and Luke Sonnet (2026). Voteview: Congressional Roll-Call Votes Database.

## Caveats

- Our copy is a snapshot taken on 23 Dec 2026. We don't maintain it: go to the source for updates and corrections.
- The score says who votes with whom. It does not say what they believe or how extreme a policy is. Left and right in 1900 were about other things than today.
- A member has one score for a whole career, unless they switch party. So the averages move mostly because new people come in, not because members change.
- From the mid-1920s to the 1980s the parties overlapped, from the 1940s on mainly because many Democrats from the South voted with Republicans. The last overlap in the House was in 2001.
- One unusual member can add a lot to the count of members in the overlap. In 1983 a single Democrat, Larry McDonald, takes it from 47 to 189.
- We count only Democrats and Republicans. Independents such as Bernie Sanders are left out.
- Members who switched party or came in halfway count too, so numbers can go over 435 or 100. The Congress of 2025 is still sitting and its scores will shift.
