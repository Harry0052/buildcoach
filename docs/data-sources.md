# Evidence sources

The public gallery uses **real photographs** and runs the actual OpenCV detector
during the build, with no generated confidence scores. Source URLs, original
SHA-256 digests, crop bounds, and license terms are recorded in the
[photo manifest](../examples/photographs/manifest.json). The public evidence
JSON also includes hashes of the cropped files actually analyzed.

- **Wagner Tamanaha, cardboard laptop stand**, two photographs from Wikimedia
  Commons: [stand alone](https://commons.wikimedia.org/wiki/File:Suporte_para_laptop_feito_com_caixa_de_papel%C3%A3o_(4875378849).jpg)
  and [partly obscured stand](https://commons.wikimedia.org/wiki/File:Suporte_para_laptop_feito_com_caixa_de_papel%C3%A3o_(4875379425).jpg),
  [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/). Crops retain
  the same license. They serve as negative, out-of-scope examples: the object
  is different from the kit and has no kit markers. The checker should withhold
  completion, even with both photographs.
- **Jasprabhjit Mehami**, [printed ArUco board camera test photo](https://github.com/jmehami1/mex_ChArUco_Pose/blob/de2399b76941c89c6d492085393c5e7b0909520e/test_images/aruco_test.png),
  [MIT](../examples/photographs/CALIBRATION-LICENSE). This is a real positive
  detector reference, not an assembly. It tests recognition and accessible
  display of measured marker corners without implying any part is attached.

The release includes only derived display crops; faces/background detail and
EXIF metadata are excluded. Rebuild those assets after development setup with
`python scripts/fetch_data.py` or `python scripts/fetch_data.py --archives /path/to/files`.
Pinned hashes make unexpected upstream changes an error rather than silently
substituting new inputs.

This small evidence collection has three curated photographs, not thousands
of observations. It does **not** validate positive full-kit completion on
real photographs. Historical synthetic regression fixtures exist separately,
are identified as synthetic, and are not included in the public gallery.
