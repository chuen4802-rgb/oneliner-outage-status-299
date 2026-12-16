#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line (make.fun Space 299).

Brief: one line, <=140 characters, for a 3 a.m. production-outage status
page. It must calm tired engineers AND nervous customers, genuinely get a
laugh, and land in one breath. Judged on calm + funny + sharp.

Candidate pool, each scored /5 on five axes in this order:
  on-topic / calming / funny / original / specific-surprise  (total /25)

 1. "We're experiencing issues and working hard to resolve them soon."
    3/2/0/0/0 = 5.  Corporate fog; calms nobody, jokes about nothing. Cut.
 2. "Sorry, the site is down. Please try again later."
    3/1/0/0/0 = 4.  An apology with no humans in it. Cut.
 3. "Our servers are taking a little nap, just like you should be."
    4/3/2/1/1 = 11. Cute but "nap" minimises a real outage. Cut.
 4. "It's not you, it's us — mostly one very confident deploy."
    3/3/3/2/3 = 14. Warm breakup joke, but no status, no next step. Cut.
 5. "Down for maintenance that was definitely planned at 3 AM."
    4/2/3/2/2 = 13. Sarcasm reads as lying to nervous customers. Cut.
 6. "We broke it, we're fixing it, coffee is involved."
    4/3/2/2/1 = 12. Honest, but coffee alone is a stock joke. Cut.
 7. "Everything's down except us: we're caffeinated, mildly betrayed by a Tuesday deploy, and posting updates every 15 minutes."
    5/4/4/3/4 = 20. Strong; "Tuesday" is oddly specific, but the line
    spends its breath on setup and the punch lands soft. Runner-up.
 8. "Your data's safe, our sleep isn't — prod fell over at 3 AM, we're awake and fixing it, next update in 15."
    5/5/3/2/2 = 17. Perfectly calm parallel, but "our sleep isn't" is
    the joke everyone writes. Cut for originality.
 9. "Prod chose 3 AM for drama; we chose coffee and revenge — fix in progress, next update in 15 minutes."
    5/3/4/3/3 = 18. "Revenge" is funny, slightly uncalm for customers.
 10. "Three engineers, one whiteboard, and the intern who said 'quick deploy' are all on it."
    3/3/4/3/4 = 17. Great cast, no clock, no customer reassurance. Cut.
 11. "Status: broken, but lovingly — updates every 15 minutes until it's not."
    4/4/3/2/1 = 14. "Lovingly" charms, then nothing unexpected. Cut.
 12. "We found the problem; unfortunately, it's awake too."
    3/2/4/3/3 = 15. Sharp, but tells customers nothing reassuring. Cut.
 13. "Half our servers are dreaming; the other half are telling on them."
    4/2/4/4/4 = 18. Lovely image, zero status information. Cut.
 14. "Down, not out: the outage is winning on points, but it has to sleep sometime."
    4/3/3/3/3 = 16. Boxing frame works, ending drifts. Cut.
 15. "We're awake so you don't have to be — fix underway, update in 15."
    5/5/2/2/1 = 15. Calmest of the pool, barely a joke. Cut.
 16. "The on-call phone rang at 3 AM and, honestly, it had a point."
    4/2/4/4/3 = 17. Insider laugh; customers feel left outside. Cut.
 17. "One bad config walked in at 3 AM; nobody here is letting it leave alone."
    4/3/3/3/3 = 16. Noir flavour, muddy meaning. Cut.
 18. "Good news: backups work. Bad news: tonight we get to prove it."
    4/4/4/3/3 = 18. Reassuring twist, but implies data danger. Cut.
 19. "Our uptime graph is doing modern art; we're restoring the classics."
    3/2/3/4/3 = 15. Clever, cold. Customers want humans, not metaphors.
 20. "We're down, we're up (personally), and prod-final-v2 has some explaining to do."
    4/3/4/3/5 = 19. Filename joke is gold for engineers, opaque to
    customers, and offers no update cadence. Runner-up.
 21. "Blame has been assigned to a cron job; absolution pending, fix in progress."
    4/3/4/4/4 = 19. Sharp and specific, but "blame" is the wrong first
    feeling on a status page. Runner-up.
 22. "Sleep is postponed, service is next — engineers online, update in 15."
    5/4/2/2/1 = 14. Tidy, forgettable. Cut.
 23. "3:03 AM: Prod is down, we're up, and the deploy button has been placed in witness protection — updates every 15 minutes."
    5/4/5/5/5 = 24. Near-final. The witness-protection image is the
    pool's best surprise; only gap is it never says the customer's
    data is safe, which is the nervous reader's first question.
 24. "3:03 AM: prod's down, your data's safe, the deploy button's in witness protection — we're up fixing it, update in 15."
    5/5/5/5/5 = 25. FINAL. Merges #23's explicit "prod's down" (a
    status page must actually name the outage) with the data-safety
    reassurance it lacked: the timestamp plants 3 a.m. instantly,
    "your data's safe" answers the customer before the joke, "deploy
    button's in witness protection" is specific, visual, and blames
    the button instead of a person (calming for engineers too), and
    "we're up fixing it — update in 15" flips down/up, ends on humans
    working, and gives a concrete next beat. One breath, no clause
    wasted, honest about what is known and what happens next.

Final line (117 characters):
3:03 AM: prod's down, your data's safe, the deploy button's in witness protection — we're up fixing it, update in 15.
"""

import os
from pathlib import Path

LINE = (
    "3:03 AM: prod's down, your data's safe, the deploy button's in "
    "witness protection — we're up fixing it, update in 15."
)


def main() -> None:
    # Validate the entry before writing anything.
    assert LINE, "entry line must not be empty"
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 140, f"entry is {len(LINE)} chars, limit is 140"
    encoded = LINE.encode("utf-8")  # raises if not encodable as UTF-8
    assert encoded.decode("utf-8") == LINE, "UTF-8 round-trip failed"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Exactly one line, no trailing newline.
    entry_path.write_bytes(encoded)
    print(f"wrote {entry_path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
