words = [
    "Apple",
    "Banana",
    "Avocado",
    "Mango",
    "apricot",
    "Orange"
]

letter = input("Enter starting letter: ").lower()

result = list(
    filter(
        lambda word: word.lower().startswith(letter),
        words
    )
)

print(result)