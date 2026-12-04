# Evidence sources

The public gallery uses **real photographs** and runs the OpenCV detector during the build. It does not invent confidence scores. Source URLs, original SHA-256 digests, crop bounds, and license terms are in the [photo manifest](../examples/photographs/manifest.json). The public evidence JSON adds the SHA-256 of each committed crop and the counts the detector returned for that file.

## Row count

The manifest has **3 photograph records**. Those three derived crops are the rows the checker analyzes. Originals are not committed. Rebuild the crops with `python scripts/fetch_data.py` (or `--archives` for local copies). A changed download fails the pinned SHA-256 check instead of being substituted.

| Id | Committed file | Bytes | Pixels | Licence | Role |
| --- | --- | --- | --- | --- | --- |
| `stand-a` | `stand-a.jpg` | 87,416 | 800×691 | CC BY-SA 2.0 | Negative example |
| `stand-b` | `stand-b.jpg` | 76,721 | 800×691 | CC BY-SA 2.0 | Negative example |
| `calibration` | `calibration.png` | 150,880 | 360×274 | MIT | Detector reference |

Byte sizes and pixel sizes are properties of the committed crops, measured when the gallery is built (`width_px` / `height_px` on each source in `evidence.json`). Detector counts for these same files are in [validation](validation.md). They are not repeated here so this file stays the license record.

## Records

- **Wagner Tamanaha, cardboard laptop stand**, two photographs from Wikimedia Commons: [stand alone](https://commons.wikimedia.org/wiki/File:Suporte_para_laptop_feito_com_caixa_de_papel%C3%A3o_(4875378849).jpg) and [partly obscured stand](https://commons.wikimedia.org/wiki/File:Suporte_para_laptop_feito_com_caixa_de_papel%C3%A3o_(4875379425).jpg), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/). The crops keep that license. They are negative, out-of-scope examples: the object is not the Desk Ledge kit and has no kit markers. The checker must withhold completion even when both photographs are supplied.
- **Jasprabhjit Mehami**, [printed ArUco board camera test photo](https://github.com/jmehami1/mex_ChArUco_Pose/blob/de2399b76941c89c6d492085393c5e7b0909520e/test_images/aruco_test.png), [MIT](../examples/photographs/CALIBRATION-LICENSE). This is a real positive detector reference, not an assembly. The committed file is the crop `[237, 141, 597, 415]` of that photograph. Both sides of the crop are under 800 px, so the thumbnail step does not shrink it further. No markers were drawn on afterwards.

The release includes only the derived display crops. Faces, background detail outside the crop, and EXIF metadata are excluded.

This collection is three photographs, not a large detection benchmark. It does **not** validate positive full-kit completion on a real photograph of the Desk Ledge. Historical synthetic regression fixtures exist separately, are labelled synthetic, and are not shown in the public gallery.
