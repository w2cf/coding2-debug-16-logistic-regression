"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "8d0f8326ecfefc671240ad889ca47051"
GRADE_HASH = "85c31f3fa2124f2ecfcdfc8c09e28c8618dae0e38d982c628ffa3fb616963d31"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
