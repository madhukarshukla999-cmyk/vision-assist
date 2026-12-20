# Data Collection Protocol (Module 1)

Rules for photographing our own INR dataset, so the data is consistent and the
test score can be trusted.

## Classes

| Folder | What goes in it |
|---|---|
| `10`, `20`, `50`, `100` | Both the **new** (Mahatma Gandhi New Series) and **old** designs. Both designs are legal tender. |
| `200`, `500` | New series only (these exist only in the new design). |
| `background` | No note in view: hands, wallets, tables, shop counters, receipts, coins, other papers. |

Out of scope: coins, ₹2000, foreign notes. Photos of them may go in `background`
so the model learns to say "no note".

## Target per class

- At least 300 photos per class, from at least 15 different physical notes per class
  (old and new designs mixed for 10/20/50/100).
- Cover every condition below. For each note, take about 20 photos:

| Condition | Examples |
|---|---|
| Side | front, back |
| Orientation | upright, upside down, tilted |
| Distance | 15 cm, 30 cm, 50 cm (glasses-to-hand distance) |
| State | flat, folded in half, crumpled, partly covered by fingers |
| Lighting | daylight, tube light, dim room, outdoors in shade |
| Background | plain table, cluttered table, hand only, shop counter |

## File naming

`<class>/<noteID>_<person>_<nn>.jpg`, for example `100/N100-07_saurabh_03.jpg`.

`noteID` identifies the **physical note** (write it on a sticky note while
shooting, not on the banknote). We split train/val/test **by noteID**: all
photos of one physical note go into the same split. Otherwise the model is
tested on notes it has already seen and the accuracy is inflated.

## Camera

- Months 1–3: team phones, held at eye level pointing down at the hands, the
  way the glasses will look.
- Month 4 onward: add photos from the ESP32-S3 OV2640 camera itself, because it
  has lower quality and different colours from a phone camera. The final test
  set should contain glasses-camera photos.

## Do not

- Do not edit, crop or filter photos.
- Do not photograph notes on screens or printed copies.
- Do not put augmented images in the test set.
