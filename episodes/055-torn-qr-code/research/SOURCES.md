# Sources and claims: How a torn QR code still scans

| Claim in the Short | Basis |
|---|---|
| Three finder squares locate the code and its direction | [1], [2] |
| Reed-Solomon error correction can restore lost data | [1] |
| Up to about 30 percent at level H | [1], [3] |

## References

1. Keyence, What Is a QR Code? https://www.keyence.com/ss/products/auto_id/barcode_lecture/basic_2d/qr/
2. National Instruments, QR Code Concepts. https://www.ni.com/docs/en-US/bundle/ni-vision/page/qr-code-concepts.html
3. Make Tech Easier, how QR codes survive damage. https://maketecheasier.com/how-qr-codes-survive-damage/

These were read as search extracts, not full documents. No engineer or subject expert has reviewed this episode.

## Simplifications on screen

- The code is real. It says HOW OUR WORLD WORKS. We tested it with two software readers: it scans whole, it scans with the first hole, and it fails with the second.
- It has 44 data pieces: 16 hold the message and 28 are repair math. The first hole damages 11. The limit is 14.
- The 30 percent is of the data pieces, not of the paper. Losing a big corner square usually stops the scan even though little data is lost.
- The dark and light squares are also flipped by a fixed pattern before printing, which a phone undoes. Not explained in the Short.
- Most codes in daily life use a lower setting and can lose less.
