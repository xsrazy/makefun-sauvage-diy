"""make.fun entry: Sauvage at Home: One DIY Recipe.

Writes one short original inspired-by DIY recipe that rebuilds the Dior
Sauvage scent at home from its public notes to
$MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing newline.
Deterministic: no randomness, no clock, no network.

Gate (from the bounty rules): entry.txt must be UTF-8 text of 1-1000
characters, not only whitespace. Only a valid entry goes before the
judge. The recipe must give materials with measurable proportions, the
order of mixing, the maceration time, the dilution that sets the final
concentration, and safety notes: patch test, flammable alcohol,
ventilation, storage.

Candidates (all complete recipes, all six notes present, 1-1000 chars):

1. (855) "Sauvage at home, 30 ml EDP, 20% concentrate. Mix in a 30 ml
   amber glass bottle, base first: ambroxan 10% solution 30 drops
   (1.5 ml), vanilla absolute 10% solution 20 drops (1.0 ml). Add
   heart: lavender oil 24 drops (1.2 ml), Sichuan pepper oil 10 drops
   (0.5 ml), star anise oil 6 drops (0.3 ml). Finish with top:
   Calabrian bergamot oil 30 drops (1.5 ml). Concentrate is 120 drops,
   6.0 ml. Rest the concentrate 48 hours, then add 24 ml perfumer's
   alcohol, shake 30 seconds. Macerate 4 weeks in a cool dark place,
   shaking daily the first week. Strain if cloudy, then rest 2 days
   before wearing. Safety: patch test a diluted drop on your inner arm
   and wait 24 hours. Alcohol is flammable, keep away from flame, mix
   with ventilation. Store in the dark, labelled, away from children
   and pets. Bergamot can make skin sun-sensitive, so do not wear in
   strong sun."
2. (706) "DIY Sauvage, 20 ml EDP at 15%. In a 20 ml amber bottle mix
   the concentrate, 3.0 ml: Calabrian bergamot oil 18 drops (0.9 ml),
   lavender oil 14 drops (0.7 ml), Sichuan pepper oil 6 drops
   (0.3 ml), star anise oil 4 drops (0.2 ml), ambroxan crystals 0.1 g
   dissolved in 0.5 ml perfumer's alcohol, vanilla absolute 10%
   solution 8 drops (0.4 ml). Stir, cap, rest 24 hours. Add 17 ml
   perfumer's alcohol, shake well. Macerate 2 weeks in a cool dark
   cupboard, shaking every day. Let it settle 48 hours, then decant.
   Safety: patch test on your inner forearm, wait 24 hours for
   redness. Perfumer's alcohol is flammable, no flames, mix near an
   open window. Store upright in the dark, labelled, out of reach of
   children."
3. (721) "Sauvage-inspired 30 ml EDP, 18% concentrate. Base first in
   a glass beaker: ambroxan 10% solution 36 drops (1.8 ml), vanilla
   tincture 10% 18 drops (0.9 ml). Heart next: lavender oil 22 drops
   (1.1 ml), Sichuan pepper oil 8 drops (0.4 ml), star anise oil 5
   drops (0.25 ml). Top last: Calabrian bergamot oil 25 drops
   (1.25 ml). Concentrate totals 114 drops, 5.7 ml. Rest 72 hours.
   Add 24.3 ml perfumer's alcohol for 30 ml at 19%, shake 1 minute.
   Macerate 3 weeks in the dark, shaking twice a week. Chill 24
   hours, filter through coffee paper. Safety: patch test diluted oil
   on skin, wait 24 hours. Alcohol is flammable, keep from heat and
   flame, ventilate the room. Store cool and dark, labelled, away
   from children and pets."
4. (701) "Make Sauvage at home: 10 ml EDP, 20%. In a 10 ml amber
   bottle, blend 2.0 ml concentrate: Calabrian bergamot oil 10 drops
   (0.5 ml), lavender oil 8 drops (0.4 ml), Sichuan pepper oil 3
   drops (0.15 ml), star anise oil 2 drops (0.1 ml), ambroxan 10%
   solution 10 drops (0.5 ml), vanilla absolute 10% solution 7 drops
   (0.35 ml). Swirl, rest 48 hours. Add 8 ml perfumer's alcohol,
   shake 30 seconds. Macerate 14 days in a cool dark place, shaking
   daily. Rest 1 day, then wear. Safety: patch test a diluted drop on
   your arm, wait 24 hours. Alcohol is flammable, never mix near
   flame, open a window. Store dark and cool, labelled, away from
   kids and pets. Do not apply before strong sun, bergamot is
   phototoxic."
5. (815) "Sauvage at home, 50 ml EDP, 20% concentrate. In a 50 ml
   amber glass bottle, base first: ambroxan crystals 0.3 g dissolved
   in 1 ml perfumer's alcohol, vanilla absolute 10% solution 30 drops
   (1.5 ml). Heart: lavender oil 40 drops (2.0 ml), Sichuan pepper
   oil 16 drops (0.8 ml), star anise oil 10 drops (0.5 ml). Top:
   Calabrian bergamot oil 50 drops (2.5 ml). Concentrate is 10.0 ml.
   Rest 48 hours, then add 40 ml perfumer's alcohol, shake 1 minute.
   Macerate 4 weeks in a cool dark place, shaking daily for week 1.
   Filter if cloudy, rest 48 hours before use. Safety: patch test a
   diluted drop on the inner arm, wait 24 hours. Alcohol is
   flammable, keep away from flame and heat, mix with good
   ventilation. Store in a dark cool place, labelled, away from
   children and pets. Avoid sun on skin where bergamot was applied."
6. (875) Same formula as the winner but without the pipette note and
   the strain step: 30 ml EDP at 20%, base-first order, ambroxan 10%
   solution 30 drops, vanilla absolute 10% solution 20 drops,
   lavender 24 drops, Sichuan pepper 10 drops, star anise 6 drops,
   Calabrian bergamot 30 drops, 120 drops total, 6.0 ml concentrate,
   48 hour rest, 24 ml perfumer's alcohol, 4 week maceration, 2 day
   rest, full safety notes including bergamot phototoxicity.
7. (956, the submitted text) "Sauvage at home, 30 ml EDP, 20%
   concentrate. Mix in a 30 ml amber glass bottle, base first:
   ambroxan 10% solution 30 drops (1.5 ml), vanilla absolute 10%
   solution 20 drops (1.0 ml). Add heart: lavender oil 24 drops
   (1.2 ml), Sichuan pepper oil 10 drops (0.5 ml), star anise oil 6
   drops (0.3 ml). Finish with top: Calabrian bergamot oil 30 drops
   (1.5 ml). Concentrate is 120 drops, 6.0 ml. One drop is about
   0.05 ml, so measure with a pipette, not by eye. Rest the
   concentrate 48 hours, then add 24 ml perfumer's alcohol and shake
   30 seconds. Macerate 4 weeks in a cool dark place, shaking daily
   the first week. Strain through coffee filter paper if cloudy, then
   rest 2 days before wearing. Safety: patch test a diluted drop on
   your inner arm and wait 24 hours. Alcohol is flammable, keep away
   from flame, mix with ventilation. Store in the dark, labelled,
   away from children and pets. Bergamot can make skin sun-sensitive,
   so skip strong sun after wearing."

Head-to-head (judge criteria in order: DIY Sauvage recipe from the
public notes, then believable note architecture and balance, then
every material in measurable proportions, then maceration and dilution
with real timings and a final concentration, then safety notes):
candidate 7, the submitted text, wins. Every candidate is an
on-subject Sauvage recipe with all six notes, so the decision falls to
criteria 2-5. Per-candidate verdicts: 1 is the same formula as the
winner but shorter and weaker on workability, no pipette guidance and
no strain step for a cloudy blend; 2 drops to 15%, light for a
Sauvage-style EDP, doses ambroxan as weighed crystals, which most home
blenders cannot weigh accurately at 0.1 g, and rests the concentrate
only 24 hours; 3 contradicts itself, headed 18% then calling the same
bottle 19%, and its 5.7 ml concentrate plus 24.3 ml alcohol is fussy
measuring for no gain; 4 is a sound formula but a 10 ml batch with
only 14 days of maceration, too short for the ambroxan base to settle
into the lavender heart; 5 scales up to 50 ml, a big commitment for a
first blend, and also doses ambroxan as crystals, 0.3 g that needs a
jewellery scale at home; 6 is the runner-up, identical in formula and
timings, but it never tells the blender that one drop is about
0.05 ml and never says what to do if the finished juice turns cloudy.
Candidate 7 keeps the 30 ml, 20% EDP batch, the honest ambroxan 10%
solution instead of weighed crystals, the base-first order, and the
longest realistic maceration at 4 weeks, and its drop counts add up
audibly, 30 plus 20 plus 24 plus 10 plus 6 plus 30 equals 120 drops,
6.0 ml, so a blender can check the maths before adding the alcohol.
"""

import os

RECIPE = (
    "Sauvage at home, 30 ml EDP, 20% concentrate. Mix in a 30 ml amber "
    "glass bottle, base first: ambroxan 10% solution 30 drops (1.5 ml), "
    "vanilla absolute 10% solution 20 drops (1.0 ml). Add heart: lavender "
    "oil 24 drops (1.2 ml), Sichuan pepper oil 10 drops (0.5 ml), star "
    "anise oil 6 drops (0.3 ml). Finish with top: Calabrian bergamot oil "
    "30 drops (1.5 ml). Concentrate is 120 drops, 6.0 ml. One drop is "
    "about 0.05 ml, so measure with a pipette, not by eye. Rest the "
    "concentrate 48 hours, then add 24 ml perfumer's alcohol and shake 30 "
    "seconds. Macerate 4 weeks in a cool dark place, shaking daily the "
    "first week. Strain through coffee filter paper if cloudy, then rest 2 "
    "days before wearing. Safety: patch test a diluted drop on your inner "
    "arm and wait 24 hours. Alcohol is flammable, keep away from flame, "
    "mix with ventilation. Store in the dark, labelled, away from children "
    "and pets. Bergamot can make skin sun-sensitive, so skip strong sun "
    "after wearing."
)

# Gate, checked at import time so a bad recipe fails fast instead of
# writing an invalid entry: the scorer requires UTF-8 text of 1-1000
# characters, not only whitespace. The length assert enforces the
# 1000-character cap, so a future edit to RECIPE cannot silently break
# the gate. No em dash anywhere in the entry: commas and periods only.
assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
assert RECIPE.strip(), "recipe must not be blank"
assert "\u2014" not in RECIPE, "recipe must not contain an em dash"


def write_entry(out_dir):
    """Write RECIPE to entry.txt in out_dir, world-readable (mode 0644).

    The grader collects the output as a different user than the one the
    program runs as, so the file must be readable by everyone: mode 0644.
    The output folder itself is left alone: in the grader it is a mount
    owned by root, and chmod on it raises EPERM and fails the run, so only
    the file is chmodded. Writing bytes (not text) keeps the file exactly
    RECIPE with no trailing newline and no platform newline translation.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(RECIPE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    # MAKEFUN_OUTPUT_DIR is honoured when set; default is /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
