"""
Logic Builder
Assignment Date: 17-02-2026
Description: Print numbers 1-50 with FizzBuzz logic and count
occurrences using loops and functions.
"""


def fizzbuzz(n):
    """
    Apply FizzBuzz logic to a number.
    - Divisible by both 3 and 5 → "FizzBuzz"
    - Divisible by 3 → "Fizz"
    - Divisible by 5 → "Buzz"
    - Otherwise → the number itself
    """
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)


def count_occurrences(results):
    """Count how many times each category appears."""
    counts = {
        "Fizz": 0,
        "Buzz": 0,
        "FizzBuzz": 0,
        "Number": 0
    }
    for result in results:
        if result == "FizzBuzz":
            counts["FizzBuzz"] += 1
        elif result == "Fizz":
            counts["Fizz"] += 1
        elif result == "Buzz":
            counts["Buzz"] += 1
        else:
            counts["Number"] += 1
    return counts


def display_results(results):
    """Display FizzBuzz results in a formatted grid."""
    print("\n📊 FizzBuzz Results (1-50):")
    print("─" * 60)

    for i, result in enumerate(results, 1):
        # Color-code the output
        if result == "FizzBuzz":
            display = f"{'FizzBuzz':>10}"
        elif result == "Fizz":
            display = f"{'Fizz':>10}"
        elif result == "Buzz":
            display = f"{'Buzz':>10}"
        else:
            display = f"{result:>10}"

        print(display, end="")
        if i % 5 == 0:
            print()  # New line every 5 items

    print("─" * 60)


def display_counts(counts):
    """Display occurrence counts in a formatted manner."""
    total = sum(counts.values())
    print("\n📈 Occurrence Summary:")
    print("─" * 40)
    print(f"  🟢 Fizz     (÷3 only)    : {counts['Fizz']:>3} times")
    print(f"  🔵 Buzz     (÷5 only)    : {counts['Buzz']:>3} times")
    print(f"  🟣 FizzBuzz (÷3 and ÷5)  : {counts['FizzBuzz']:>3} times")
    print(f"  ⚪ Numbers  (neither)     : {counts['Number']:>3} times")
    print(f"  {'─' * 36}")
    print(f"  📊 Total                  : {total:>3}")
    print("─" * 40)


def generate_fizzbuzz_list(start, end):
    """Generate FizzBuzz results for a range of numbers."""
    return [fizzbuzz(n) for n in range(start, end + 1)]


def main():
    """Main function to run the FizzBuzz Logic Builder."""
    print("=" * 55)
    print("       🧮  LOGIC BUILDER - FizzBuzz  🧮")
    print("=" * 55)
    print("\n  Rules:")
    print("  • Divisible by 3       → Fizz")
    print("  • Divisible by 5       → Buzz")
    print("  • Divisible by 3 & 5   → FizzBuzz")
    print("  • Otherwise            → Number itself")

    # Generate results for 1-50
    results = generate_fizzbuzz_list(1, 50)

    # Display results
    display_results(results)

    # Count and display occurrences
    counts = count_occurrences(results)
    display_counts(counts)

    # Additional analysis
    print("\n🔍 Additional Insights:")
    print("─" * 40)

    fizz_numbers = [i for i in range(1, 51) if i % 3 == 0 and i % 5 != 0]
    buzz_numbers = [i for i in range(1, 51) if i % 5 == 0 and i % 3 != 0]
    fizzbuzz_numbers = [i for i in range(1, 51) if i % 3 == 0 and i % 5 == 0]

    print(f"  Fizz numbers     : {fizz_numbers}")
    print(f"  Buzz numbers     : {buzz_numbers}")
    print(f"  FizzBuzz numbers : {fizzbuzz_numbers}")
    print("─" * 40)

    print("\n✅ Logic Builder complete!")


if __name__ == "__main__":
    main()
