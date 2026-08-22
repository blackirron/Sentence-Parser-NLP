import spacy
import benepar
import shutil
import os

# --------------------------------------------------
# Load spaCy
# --------------------------------------------------

nlp = spacy.load("en_core_web_sm")


# --------------------------------------------------
# Add Benepar only when constituency parsing is used
# --------------------------------------------------

def load_benepar():
    if not nlp.has_pipe("benepar"):
        nlp.add_pipe(
            "benepar",
            config={"model": "benepar_en3"}
        )


# --------------------------------------------------
# Utility
# --------------------------------------------------

def terminal_width():
    return shutil.get_terminal_size((120, 30)).columns


# --------------------------------------------------
# Dependency visualization
# --------------------------------------------------

def dependency_visualization(sentence):
    doc = nlp(sentence)
    tokens = list(doc)

    if not tokens:
        return

    # --------------------------------------------------
    # Token positions
    # --------------------------------------------------

    spacing = 4

    labels = [token.text for token in tokens]

    # Make each word occupy enough space
    positions = []
    current = 0

    for word in labels:
        positions.append(current)
        current += len(word) + spacing

    total_width = max(current + 2, len(sentence) + 10)

    # Don't make the terminal line absurdly wide
    width = max(total_width, 1)

    # --------------------------------------------------
    # Store dependency edges
    # --------------------------------------------------

    edges = []

    for token in tokens:

        # Ignore ROOT -> ROOT
        if token.dep_ == "ROOT":
            continue

        head = token.head.i
        dependent = token.i

        edges.append((head, dependent))

    # --------------------------------------------------
    # Assign levels to arcs
    # Avoid overlapping arcs where possible
    # --------------------------------------------------

    levels = []

    for head, dependent in edges:

        left = min(positions[head], positions[dependent])
        right = max(
            positions[head] + len(labels[head]) // 2,
            positions[dependent] + len(labels[dependent]) // 2
        )

        assigned = None

        for level, occupied in enumerate(levels):

            collision = False

            for old_left, old_right in occupied:
                if not (right < old_left or left > old_right):
                    collision = True
                    break

            if not collision:
                assigned = level
                occupied.append((left, right))
                break

        if assigned is None:
            assigned = len(levels)
            levels.append([(left, right)])

        edges[edges.index((head, dependent))] = (
            head,
            dependent,
            assigned
        )

    # --------------------------------------------------
    # Prepare canvas
    # --------------------------------------------------

    arc_height = len(levels)

    canvas = [
        [" "] * width
        for _ in range(arc_height * 2 + 2)
    ]

    # --------------------------------------------------
    # Draw arcs
    # --------------------------------------------------

    for head, dependent, level in edges:

        head_center = (
            positions[head]
            + len(labels[head]) // 2
        )

        dependent_center = (
            positions[dependent]
            + len(labels[dependent]) // 2
        )

        y = level * 2

        left = min(head_center, dependent_center)
        right = max(head_center, dependent_center)

        # Horizontal top of arc
        for x in range(left + 1, right):
            canvas[y][x] = "─"

        # Left and right vertical sides
        canvas[y][left] = "╭"
        canvas[y][right] = "╮"

        if head_center > dependent_center:
            # Head is on the right
            canvas[y][right] = "╮"
        else:
            # Head is on the left
            canvas[y][left] = "╭"

        canvas[y + 1][left] = "│"
        canvas[y + 1][right] = "│"

        # Arrow goes INTO the dependent
        arrow_pos = dependent_center

        canvas[y][arrow_pos] = "┬"
        canvas[y + 1][arrow_pos] = "↓"

    # --------------------------------------------------
    # Print arcs
    # --------------------------------------------------

    print("\n" + "DEPENDENCY PARSE".center(min(width, terminal_width())))
    print()

    for row in canvas:
        print("".join(row).rstrip())

    # --------------------------------------------------
    # Print words
    # --------------------------------------------------

    word_line = [" "] * width

    for i, word in enumerate(labels):
        start = positions[i]

        for j, char in enumerate(word):
            if start + j < width:
                word_line[start + j] = char

    print("".join(word_line).rstrip())

    # --------------------------------------------------
    # Print root
    # --------------------------------------------------

    root = next(
        (token for token in tokens if token.dep_ == "ROOT"),
        None
    )

    if root:
        root_center = (
            positions[root.i]
            + len(root.text) // 2
        )

        root_line = [" "] * width

        marker = "◆"

        if root_center < width:
            root_line[root_center] = marker

        print("".join(root_line).rstrip())

    print()


# --------------------------------------------------
# Dependency array
# --------------------------------------------------

def dependency_array(sentence):

    doc = nlp(sentence)

    print("\nDEPENDENCY RELATIONSHIPS")
    print("-----------------------")

    for token in doc:

        if token.dep_ == "ROOT":
            continue

        print(
            f"{token.head.text} → {token.text}"
        )

    print()


# --------------------------------------------------
# Constituency tree
# --------------------------------------------------

def constituency_tree(doc):

    tree = list(doc.sents)[0]._.parse_string

    tokens = tree.replace("(", " ( ").replace(")", " ) ").split()

    index = 0

    def parse_node():

        nonlocal index

        index += 1

        label = tokens[index]
        index += 1

        children = []

        while tokens[index] != ")":

            if tokens[index] == "(":
                children.append(parse_node())
            else:
                children.append(tokens[index])
                index += 1

        index += 1

        return label, children

    root = parse_node()

    lines = []

    def render(node, prefix="", is_last=True, root=False):

        label, children = node

        if root:
            lines.append("Sentence")
        else:
            connector = "└── " if is_last else "├── "
            lines.append(prefix + connector + label)

        # POS → word
        if len(children) == 1 and isinstance(children[0], str):
            lines[-1] += " " + children[0]
            return

        if root:
            child_prefix = ""
        else:
            child_prefix = prefix + (
                "    " if is_last else "│   "
            )

        for i, child in enumerate(children):

            render(
                child,
                child_prefix,
                i == len(children) - 1,
                False
            )

    render(root, root=True)

    print("\nCONSTITUENCY PARSE")
    print("------------------")
    print("\n".join(lines))
    print()


# --------------------------------------------------
# Main menu
# --------------------------------------------------

def main():

    while True:

        os.system("clear")

        print("=" * 60)
        print("                 NLP PARSER")
        print("=" * 60)

        sentence = input(
            "\nEnter a sentence (or type 'q' to quit):\n> "
        ).strip()

        if sentence.lower() in {"q", "quit", "exit"}:
            print("\nGoodbye!")
            break

        if not sentence:
            print("\nPlease enter a sentence.")
            input("\nPress Enter to continue...")
            continue

        print("\nChoose parsing type:")
        print("1. Dependency parsing")
        print("2. Constituency parsing")
        print("q. Quit")

        choice = input("\n> ").strip().lower()

        if choice == "q":
            print("\nGoodbye!")
            break

        # ------------------------------------------
        # Dependency
        # ------------------------------------------

        if choice == "1":

            dependency_array(sentence)
            dependency_visualization(sentence)

        # ------------------------------------------
        # Constituency
        # ------------------------------------------

        elif choice == "2":

            load_benepar()

            doc = nlp(sentence)

            constituency_tree(doc)

        else:

            print("\nInvalid choice.")

        print("\n" + "-" * 60)

        again = input(
            "Press Enter to parse another sentence, "
            "or type q to quit:\n> "
        ).strip().lower()

        if again in {"q", "quit", "exit"}:
            print("\nGoodbye!")
            break


# --------------------------------------------------
# Run
# --------------------------------------------------

if __name__ == "__main__":
    main()
