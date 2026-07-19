import string


def estimate_crack_time(password):
    # Character pool size nikaalna (kitne possible characters use hue hain)
    pool_size = 0

    if any(c in string.ascii_lowercase for c in password):
        pool_size += 26
    if any(c in string.ascii_uppercase for c in password):
        pool_size += 26
    if any(c in string.digits for c in password):
        pool_size += 10
    if any(c in string.punctuation for c in password):
        pool_size += 32

    if pool_size == 0:
        return "Instant (empty password)"

    # Total possible combinations
    total_combinations = pool_size ** len(password)

    # Hacker ki speed - modern GPU se ek second me kitne guesses
    guesses_per_second = 1_000_000_000  # 1 billion guesses/sec (average brute-force attack)

    # Average case me hacker aadha time me hi mil jaata hai
    seconds = (total_combinations / 2) / guesses_per_second

    return format_time(seconds)


def format_time(seconds):
    if seconds < 1:
        return "Instantly"
    elif seconds < 60:
        return f"{seconds:.1f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.1f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.1f} hours"
    elif seconds < 31536000:
        return f"{seconds/86400:.1f} days"
    elif seconds < 31536000 * 100:
        return f"{seconds/31536000:.1f} years"
    else:
        return "Centuries (practically uncrackable)"