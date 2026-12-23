# charter-hunt

Looking for lost Anglo-Saxon charters in manuscripts that are already online.

A charter is a legal document in which a king, bishop or lord grants land or rights. Some from before 1066 survive only because someone copied them out centuries later. Cambridge's charter specialists say there is ["no doubt whatsoever"](https://kemble.robinson.cam.ac.uk/additions-to-the-corpus/) that more are waiting to be found, most likely in copies made from monastery books that are now lost.

**Status: the reading test passed and the first manuscript is being read. Nothing has been found.**

**Test result (23 December 2026):** the model found all 12 pages with known charters and raised no false alarms on the other 11. The pages came from two medieval manuscripts in fairly neat book hands. That does not show it can read hurried 17th-century handwriting, which is what most of the candidates are in.

## How it works

1. **Find where to look.** Take the manuscripts already known to hold these charters, from the [Electronic Sawyer](https://esawyer.lib.cam.ac.uk/), and compare them with what libraries have put online. The interesting ones are online, hold copies of charters, and are not on the known list.
2. **Test the reader first.** Mix pages with known charters among other pages from the same manuscripts, hide the answers, and see how many an AI model finds. If it misses more than 1 in 10, stop.
3. **Read the candidates.** Anything that looks like a pre-1066 charter is checked against the known list.
4. **Ask a specialist.** A match that isn't on the list is a lead, not a discovery. Medieval monks forged charters too.

## What's here

- `data/candidates.csv`: manuscripts worth reading, and what has been checked about each
- `scripts/make_test.py`: builds the blind reading test
- `scripts/score_test.py`: scores the blind reading in `data/test_blind_reading.csv` against `data/test_key.csv`
- `scripts/fetch_ms.py`: downloads one manuscript's images, slowly, from its IIIF manifest

Manuscript images are not included. They belong to the libraries that hold them, which set their own terms.
