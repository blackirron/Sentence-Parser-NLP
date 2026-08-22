import spacy
import benepar

# -----------------------------
# Load NLP pipeline
# -----------------------------

nlp = spacy.load("en_core_web_sm")
nlp.add_pipe("benepar", config={"model": "benepar_en3"})


# -----------------------------
# Dependency parsing
# -----------------------------

def dependency_parse(doc):
    return [
        (token.head.text, token.text, token.dep_)
        for token in doc
        if token.dep_ != "ROOT"
    ]


# -----------------------------
# Constituency tree
# -----------------------------

def constituency_tree(doc):
    """
    Convert Benepar's bracketed constituency tree
    into a Linux-tree-style structure.
    """

    tree = list(doc.sents)[0]._.parse_string

    # Tokenize brackets
    tokens = tree.replace("(", " ( ").replace(")", " ) ").split()

    # Parse bracket structure
    index = 0

    def parse_node():
        nonlocal index

        assert tokens[index] == "("
        index += 1

        label = tokens[index]
        index += 1

        children = []

        while tokens[index] != ")":

            if tokens[index] == "(":
                children.append(parse_node())

            else:
                # Leaf word
                children.append(tokens[index])
                index += 1

        index += 1

        return label, children

    root = parse_node()

    # Print tree
    lines = []

    def print_tree(node, prefix="", is_last=True, root=True):
        label, children = node

        if root:
            lines.append(label)
        else:
            connector = "└── " if is_last else "├── "
            lines.append(prefix + connector + label)

        # If this is a POS node with a word
        if len(children) == 1 and isinstance(children[0], str):
            lines[-1] += " " + children[0]
            return

        child_prefix = prefix if root else prefix + ("    " if is_last else "│   ")

        for i, child in enumerate(children):
            print_tree(
                child,
                child_prefix,
                i == len(children) - 1,
                root=False
            )

    print_tree(root)

    return "\n".join(lines)


# -----------------------------
# Main parser
# -----------------------------

def parse(sentence, mode="dependency"):

    doc = nlp(sentence)

    if mode == "dependency":
        return dependency_parse(doc)

    elif mode == "constituency":
        return constituency_tree(doc)

    else:
        raise ValueError(
            "mode must be 'dependency' or 'constituency'"
        )


# -----------------------------
# Example
# -----------------------------

sentence = "The student submitted the assignment yesterday."

print("\nDEPENDENCY PARSING:")
for head, dependent, relation in parse(sentence, "dependency"):
    print(f"{head} -> {dependent}  [{relation}]")


print("\nCONSTITUENCY PARSING:")
print(parse(sentence, "constituency"))
