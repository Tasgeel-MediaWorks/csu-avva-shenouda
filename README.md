# CSU Avva Shenouda

CSU Avva Shenouda is a fully Unicode-compliant font with a focus on Coptic base and supplement glyphs.

## Updating the font

The master design is kept in FontCreator. The UFO in `sources/` is exported from it, and the font is built from that UFO with free tools, as Google Fonts requires.

1. In FontCreator, export the font as UFO, replacing `sources/CSUAvvaShenouda-Regular.ufo`.
2. Install the tools once:
   ```
   pip install gftools fontbakery[googlefonts]
   ```
3. From the `sources` folder, run:
   ```
   python prepare_ufo.py
   gftools builder config.yaml
   ```
   `prepare_ufo.py` restores the Google Fonts settings an export doesn't carry, and lists anything that needs fixing in FontCreator.
4. Check the new font in `fonts/ttf/`:
   ```
   fontbakery check-googlefonts fonts/ttf/CSUAvvaShenouda-Regular.ttf
   ```

## License & Attributions
This Font Software is licensed under the SIL Open Font License, Version 1.1. See `OFL.txt`.

This font's Latin and Greek glyphs come from Steve Matteson’s Tinos typeface (https://github.com/googlefonts/tinos), which is licensed under the SIL Open Font License, Version 1.1. They are used with Steve Matteson’s permission.