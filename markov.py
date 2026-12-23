import random
from collections import defaultdict, Counter

# Function to build Markov Chain
def build_markov_chain(words, order):

    markov = defaultdict(Counter)

    for i in range(order, len(words)):
        current = tuple(words[i-order:i])
        next_word = words[i]

        markov[current][next_word] += 1

    return markov


# Function to generate text
def generate_text(markov, order, length):

    current = random.choice(list(markov.keys()))

    generated_text = list(current)

    for i in range(length):

        if current not in markov:
            break

        next_words = list(markov[current].keys())
        probabilities = list(markov[current].values())

        next_word = random.choices(
            next_words,
            weights=probabilities
        )[0]

        generated_text.append(next_word)

        current = tuple(generated_text[-order:])

    return " ".join(generated_text)


# Main program
print("================================")
print("     MARKOV TEXT GENERATOR")
print("================================")

# Get input from user
text = input("\nEnter your sample text:\n")

words = text.split()

if len(words) < 3:
    print("Please enter at least three words.")

else:

    order = int(input("\nEnter Markov order (1 or 2): "))

    if order not in (1, 2) or order >= len(words):
        print("Please enter a valid Markov order.")

    else:

        length = int(input("Enter number of words to generate: "))

        if length < 1:
            print("Please enter a positive number.")

        else:

            # Build the model
            markov = build_markov_chain(words, order)

            print("\nMarkov Chain Model Created Successfully!")

            # Display probabilities
            print("\nWord Transition Probabilities:")

            for current, next_words in list(markov.items())[:5]:

                total = sum(next_words.values())

                print("\n", " ".join(current))

                for word, count in next_words.items():

                    probability = count / total

                    print(word, ":", round(probability, 2))

            # Generate new text
            result = generate_text(markov, order, length)

            print("\n================================")
            print("       GENERATED TEXT")
            print("================================")

            print(result)