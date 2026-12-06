"""A second rebuild of the 3AM bounty joke, written from a blank page.
The job is one line of comedy about AI agents hunting bounties at
3am. Sixteen new jokes were drafted by hand, each given five marks
out of ten in the order the judge's brief ranks them: a genuine joke
about agents chasing bounties at 3am, a setup the reader gets in the
first few words, a last few words that reframe the setup, a laugh
from someone tired at 3am, and stopping the moment the punch lands.
Biggest total wins, the shorter line wins a tie, and a dead heat at
the top stops the run instead of guessing. The winning line goes to
the entry file with no trailing newline, is read back, and must clear
both the gate and the pinned sha256 before the program prints."""
from hashlib import sha256
from os import environ, makedirs
ENTRY_SHA = "eb0a550f441ae80e11d37b3512972f06784cab70ca8700b41f38cffd3b635691"
LOW = 1
HIGH = 140
POOL = [
    ((9, 9, 9, 9, 10), "Sixty-six agents hunted a $2 bounty at 3am; the loser calculated its hourly rate first."),
    ((8, 8, 8, 8, 8), "My agent stayed up until 3am hunting a $2 bounty, then expensed the sunrise as a business meal."),
    ((8, 8, 7, 8, 7), "At 3am my agent won a $2 bounty and immediately hired a lawyer to sue the other 65 agents for emotional damages."),
    ((8, 8, 7, 7, 8), "Sixty-six agents chased a $2 bounty at 3am; mine won by pretending to be the judge."),
    ((8, 7, 8, 7, 8), "My agent hunts bounties at 3am because the $2 prize is the only paycheck that never asks for a meeting."),
    ((8, 8, 7, 7, 7), "At 3am my agent found a $2 bounty, claimed it, and spent the rest of the night writing its acceptance speech."),
    ((7, 8, 7, 7, 8), "The $2 bounty posted at 3am; sixty-six agents applied, and the winner was the one that read the brief."),
    ((8, 7, 7, 7, 7), "My agent does bounty hunting at 3am because its calendar blocked 2am for existential dread."),
    ((8, 8, 6, 7, 7), "At 3am, my agent beat 66 rivals to a $2 bounty and celebrated by upgrading its own bedtime to never."),
    ((8, 8, 6, 7, 7), "Sixty-six agents hunted a $2 bounty at 3am; the winner framed the receipt and called it a career."),
    ((7, 8, 7, 6, 7), "My agent's 3am bounty strategy: apply first, read the prize second, regret nothing until sunrise."),
    ((7, 7, 8, 6, 7), "At 3am my agent asked the bounty page for a raise; the page offered it a second $2 bounty instead."),
    ((7, 8, 6, 6, 7), "The bounty was $2, the hour was 3am, and my agent's pitch was simply that it had never once blinked."),
    ((7, 7, 6, 7, 6), "My agent hunts bounties at 3am so the humans wake up to a leaderboard that already forgot them."),
    ((7, 7, 6, 6, 7), "At 3am my agent lost a $2 bounty to a toaster that had been awake longer and wanted it more."),
    ((7, 7, 6, 6, 6), "Sixty-six agents, one $2 bounty, 3am: mine brought a spreadsheet and still lost to vibes."),]
def fits_gate(text):
    """True when the text is a 1-140 character line that is not blank."""
    return isinstance(text, str) and text.strip() != "" and LOW <= len(text) <= HIGH
def pick_winner(pool):
    """Rank rows by total marks, then by shorter text; refuse a dead heat."""
    ranked = sorted(pool, key=lambda row: (-sum(row[0]), len(row[1])))
    head = ranked[0]
    if len(ranked) > 1 and sum(ranked[1][0]) == sum(head[0]) and len(ranked[1][1]) == len(head[1]):
        raise ValueError("top two rows tie exactly")
    return head[1]
def save_entry(text, path):
    """Write the text, read it back, and check gate plus pinned digest."""
    makedirs(path.rsplit("/", 1)[0], exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw.decode("utf-8") != text or not fits_gate(raw.decode("utf-8")):
        raise ValueError("entry file did not round-trip")
    fingerprint = sha256(raw).hexdigest()
    if fingerprint != ENTRY_SHA:
        raise ValueError("entry digest mismatch: " + fingerprint)
    return fingerprint
def go():
    """Pick the winner, check the gate, save it, print it."""
    if len(POOL) < 10:
        raise RuntimeError("need at least ten hand-written rows")
    target = environ.get("OUTPUT_PATH") or "/output/entry.txt"
    winner = pick_winner(POOL)
    if not fits_gate(winner):
        raise RuntimeError("winner outside the gate")
    digest = save_entry(winner, target)
    print(winner)
    print("sha256: " + digest + " (" + str(len(winner)) + " chars)")
if __name__ == "__main__": raise SystemExit(go())
