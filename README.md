# Laundry Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Log laundry loads, track detergent use, and know what needs washing next.

## Features

- Log loads by type (whites, colours, delicates, towels, bedding)
- Correct wash temperature suggested per load type
- Detergent tracking - know how many washes are left
- Summary by load type and total items washed

## How to Run

```bash
python3 laundry_tracker.py
```

For a quick non-interactive demo, run:

```bash
python3 laundry_tracker.py --demo
```

Requires only Python 3.8+ — no extra packages (standard library only).

## Example Output

```
Laundry Tracker - Summary
Loads done: 3 | Items washed: 25
By type: {'colours': 1, 'whites': 1, 'towels': 1}
Detergent left: 880 ml (~22 washes left)
```

## Author

Author: Shabd Vyas — Junior AI Engineer
