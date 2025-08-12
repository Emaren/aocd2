def is_safe(report):
    diffs = [b - a for a, b in zip(report, report[1:])]
    # Check if all diffs are positive (increasing) or negative (decreasing)
    if all(d > 0 for d in diffs) or all(d < 0 for d in diffs):
        # Check if all absolute differences are between 1 and 3
        return all(1 <= abs(d) <= 3 for d in diffs)
    return False

with open("input.txt") as f:
    reports = [list(map(int, line.split())) for line in f]

safe_count = sum(is_safe(report) for report in reports)
print(safe_count)
