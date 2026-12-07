# Worked exercise — The press log

**Proposed Academy exercise.** This original file-handling brief shows what a learner receives, what the teacher can review and how two clients can verify the same assignment. The generator is an example for this exercise.

## Learner brief

A citrus press logs how many millilitres it produces on each stroke. Open `press.txt` in the working directory. Find the total volume and the longest unbroken run of strokes that produced **at least 120 mL**.

The first line contains the number of readings, from 0 to 2,000 inclusive. The following lines each contain one decimal integer from 0 to 255 inclusive. The supplied data follow this format. Print two decimal integers on one line, separated by a single space, followed by a newline. If no reading reaches the threshold, the longest run is zero. If the file cannot be opened, write a message to standard error and return a nonzero exit status.

**Sample `press.txt`**

```text
6
120
90
150
120
110
140
```

**Expected output**

```text
730 2
```

The two consecutive qualifying strokes are 150 and 120. The final 140 starts a new run. Try the sample first, then replace it with your assigned file and run the same program.

## Teaching and checking

| Item | Contract |
| --- | --- |
| ID and revision | `press-log`, exercise revision `1`, generator version `1`. Proposed C17 exercise following loops, functions and file I/O. |
| Hints | Start by reading the count. Keep a running total, the length of the current streak and the longest streak so far. Check what happens when the final reading extends a streak. |
| Bounds | The largest valid total is 510,000. A C `long` is sufficient for the total. The solution can read one line at a time. |
| Visible checks | No readings → `0 0`. Readings `119, 120, 120` → `359 2`. Three readings of `119` → `357 0`. Check the missing-file behavior separately. |
| Review prompt | Ask the learner to explain why an answer stays correct when the longest run ends on the last line. Check that the opened file is closed. |
| Comparison | For successful runs, normalize CRLF to LF and then compare exactly. Check for a successful exit. For a missing file, check for nonempty standard error and a nonzero exit. |

## Reproducible personal file

Use a 32-character lowercase hexadecimal profile key generated locally. Keys shown below are public fixtures. The version-1 personal file always has 64 readings, giving every learner the same amount of input.

1. For each block number `0` and `1`, take six strings in order — `klisson-academy`, `press-log`, `1` (exercise revision), `1` (generator version), the profile key and the decimal block number. Join them with one LF character between strings and no trailing LF.
2. Hash each UTF-8 string with SHA-256. Concatenate the two **raw 32-byte digests** in block order. Each byte, interpreted as an unsigned integer, is one reading.
3. Replace readings at zero-based indices `0` and `1` with `119` and `120` respectively. Every file now exercises the threshold.
4. Write `64` on its own line, then each reading as an unsigned decimal integer on its own line. Encode as UTF-8 without a byte-order mark and use LF after every line, including the last.

| Public profile key | SHA-256 of exact file bytes | Expected output |
| --- | --- | --- |
| `00000000000000000000000000000000` | `0fa6dc167a6a74b6ac729807cb1df1a257980099952e30334ac0d880f538d195` | `8706 6` |
| `00000000000000000000000000000001` | `940ed79e0893958080ab0c1bd8306caeb7b2e47e8b6af7d1e0c0453635d03838` | `8806 4` |

A teacher can use either public vector to check a port without handling student identifiers. Reopening an assignment uses its stored revision and key. Exporting the assigned `press.txt` alongside the source also lets a learner run it with an ordinary desktop compiler.

[Academy authoring guide](authoring.md) · [Curriculum](curriculum.md)
