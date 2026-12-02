"""
ASSESSMENT 3.7: SORTING ALGORITHMS
Student: LAPARAN KENT NICO
Sorting method: Bubble Sort (alphabetical order, A-Z)

This program:
1. Uses the student's full name.
2. Keeps only alphabetic characters (spaces and symbols are excluded).
3. Removes duplicate letters while preserving their first-occurrence order
   in the unsorted array.
4. Makes a separate copy and sorts it using Bubble Sort.
5. Displays both arrays.
"""

FULL_NAME = "LAPARAN KENT NICO"


def create_unique_letter_array(name):
    """Return unique alphabetic letters in their original order."""
    letters = []

    for character in name.upper():
        if character.isalpha() and character not in letters:
            letters.append(character)

    return letters


def bubble_sort(items):
    """Sort a list in ascending alphabetical order using Bubble Sort."""
    result = items.copy()
    length = len(result)

    for pass_number in range(length - 1):
        swapped = False

        for index in range(length - pass_number - 1):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = (
                    result[index + 1],
                    result[index],
                )
                swapped = True

        # Stop early if a complete pass makes no swaps.
        if not swapped:
            break

    return result


def main():
    unsorted_array = create_unique_letter_array(FULL_NAME)
    sorted_array = bubble_sort(unsorted_array)

    print("=" * 42)
    print("       ASSESSMENT 3.7")
    print("       SORTING ALGORITHMS")
    print("=" * 42)
    print(f"Student Name: {FULL_NAME}")
    print("\nUnsorted Array:")
    print(unsorted_array)
    print("\nSorted Array:")
    print(sorted_array)
    print("\nSorting Method: Bubble Sort")
    print("Sorting Order: Alphabetical (A-Z)")
    print("=" * 42)


if __name__ == "__main__":
    main()
