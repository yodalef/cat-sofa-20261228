# The Cat Who Definitely Didn't

[![make.fun](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/yodalef/cat-sofa-20261228/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/yodalef/cat-sofa-20261228/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

Every cat owner knows this exact moment. You walk into the living room and
something is off. The sofa, which was perfectly fine this morning, now looks
like it lost an argument. Stuffing is escaping from the armrest in soft white
clouds. Pale claw marks rake across the cushions in neat sets of three. One
cushion has been evicted entirely and lies face-down on the rug like a fallen
soldier. There is a suspiciously cat-shaped dent pressed into the seat, still
warm. Tufts of orange fur decorate every surface, a trail of evidence so
obvious it might as well be signed.

And beside the wreckage sits the cat.

Not hiding. Not running. Sitting upright in the foreground with its front
paws placed neatly together, eyes wide and shining, gaze drifting up toward
the ceiling as if admiring the paintwork. The expression says everything:
*I have never seen this sofa before in my life. I was asleep. Perhaps the
sofa did this to itself. Have you considered that?*

This little program draws that single frozen moment as one square image.
There is no caption, because none is needed; the joke is the contrast
between the angelic suspect and the disaster behind it. A small golden halo
floats above the cat's ears to underline the performance, complete with a
few sparkles, because this cat is not merely innocent — it is *radiantly*
innocent, and it would like the record to reflect that.

## What the picture shows

The scene is built from large, bold shapes so it reads instantly even as a
tiny thumbnail:

- **The suspect**, front and center-left: a round orange tabby with a cream
  belly and muzzle, striped tail curled around its side, blush on its
  cheeks, whiskers fanned out, and those enormous upward-gazing eyes that
  have clearly never contemplated violence against furniture.
- **The victim**, a deep teal sofa stretching across the background. The
  teal was chosen deliberately: it makes the orange cat pop forward, and it
  makes the pale claw marks and white stuffing glow against the fabric.
- **The evidence**, scattered generously: a shredded right armrest with
  stuffing bursting out and fabric flaps dangling, claw slashes on the
  armrest, back cushion, and seat, a cat-shaped dent (complete with ear
  points) pressed into the cushion, loose stuffing puffs that have drifted
  down to the floor, shed fur tufts on the cushions and rug, and one mustard
  cushion knocked clean off the sofa onto the floor — itself bearing claw
  marks, because of course it does.
- **The room**, kept warm and simple: cream walls, a glowing window, wooden
  floorboards, and a red rug that anchors the foreground. Everything stays
  abstract and text-free so the eye goes straight to cat versus sofa.

## How it works

The whole illustration is drawn procedurally with Pillow in `main.py`. There
are no image assets, no fonts, and no randomness — every run produces the
identical picture, pixel for pixel. The drawing is organized into small
helper functions, each responsible for one layer of the scene:

- `draw_room` lays down the wall, window, floor, and rug.
- `draw_sofa` builds the sofa and then lovingly destroys parts of it:
  torn opening, stuffing puffs, claw marks, the telltale dent, and fur.
- `draw_toppled_cushion` adds the fallen cushion as a tilted slab on the rug.
- `draw_cat` paints the star of the show, from striped tail to halo.
- Small helpers like `puff`, `claw_marks`, and `fur_tuft` stamp the
  repeating evidence wherever it is needed, which keeps the damage
  consistent in style across the scene.

The canvas is 1024×1024 pixels, and the result is saved as a single PNG.
Because the shapes are flat colors with strong silhouettes, the file stays
small while remaining crisp at any size.

## Running it

You need Python 3 and Pillow. Then simply run:

```sh
python3 main.py
```

By default the image is written to `/output/entry.png`. If you would rather
send it somewhere else, point the `OUTPUT_DIR` environment variable at any
folder you like:

```sh
OUTPUT_DIR=/tmp/my-pictures python3 main.py
```

The folder is created automatically if it does not exist yet, and the only
file produced is `entry.png` inside it.

## A note on the verdict

No jury could convict this cat. The paws are together. The halo is
gleaming. The eyes are full of starlight. The sofa, admittedly, is in
pieces, the cushion is on the floor, and the dent is shaped exactly like a
certain orange somebody — but those are circumstances, and circumstances
are not proof. The cat rests its case, and shortly afterward, it will rest
itself, probably in the dent, which it has never seen before.
