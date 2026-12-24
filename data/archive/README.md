# Archived BfArM shortage snapshots (Internet Archive)

Historical copies of the public BfArM Lieferengpass CSV
(`https://anwendungen.pharmnet-bund.de/lieferengpassmeldungen/public/csv`),
downloaded manually from the Internet Archive Wayback Machine on 2026-12-23.

- 11 unique snapshots, 21 July 2024 to 23 September 2026.
- Each file is the original download, gzip-compressed, otherwise unchanged
  (Windows-1252 encoding, semicolon-separated).
- `capture_date` is taken from the original BfArM file name
  (`LEMeldungen_YYYY-MM-DD-HH-MM-SS.csv`), kept in `archive_manifest.csv`.
- `sha256_uncompressed` is the checksum of the original CSV before compression.
- The format changed from 22 to 23 columns in April 2025.

Known gap: no distinct snapshot between 16 April 2025 and 6 February 2026.
Other Wayback captures in that period returned the April 2025 file.

Daily snapshots from 22 December 2026 onwards are in `data/` and listed in
the top-level `manifest.csv`.
