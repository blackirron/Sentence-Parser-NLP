import spacy
from spacy import displacy
import benepar


# --------------------------------------------------
# Load spaCy dependency parser
# --------------------------------------------------

nlp = spacy.load("en_core_web_sm")


# --------------------------------------------------
# Constituency tree printer
# --------------------------------------------------

def constituency_tree(doc):
    tree = list(doc.sents)[0]._.parse_string

    # Tokenize brackets
    tokens = tree.replace("(", " ( ").replace(")", " ) ").split()

    index = 0

    def parse_node():
        nonlocal index

        index += 1  # skip "("

        label = tokens[index]
        index += 1

        children = []

        while tokens[index] != ")":

            if tokens[index] == "(":
                children.append(parse_node())
            else:
                children.append(tokens[index])
                index += 1

        index += 1  # skip ")"

        return label, children

    root = parse_node()

    lines = []

    def print_tree(node, prefix="", is_last=True, root=True):

        label, children = node

        if root:
            lines.append("Sentence")
        else:
            connector = "└── " if is_last else "├── "
            lines.append(prefix + connector + label)

        # POS tag + word
        if len(children) == 1 and isinstance(children[0], str):
            lines[-1] += " " + children[0]
            return

        if root:
            child_prefix = ""
        else:
            child_prefix = prefix + ("    " if is_last else "│   ")

        for i, child in enumerate(children):
            print_tree(
                child,
                child_prefix,
                i == len(children) - 1,
                False
            )

    print_tree(root)

    return "\n".join(lines)


# --------------------------------------------------
# Dependency parser
# --------------------------------------------------

def dependency_parse(sentence):

    doc = nlp(sentence)

    # Print dependency array
    print("\nDEPENDENCY ARRAY:")
    for token in doc:
        if token.dep_ != "ROOT":
            print(
                f"{token.head.text} -> "
                f"{token.text} "
                f"[{token.dep_}]"
            )

    # Create visual dependency tree
    html = displacy.render(
        doc,
        style="dep",
        page=True,
        options={
            "distance": 120,
            "compact": True,
            "offset_x": 50,
            "word_spacing": 30,
        }
    )

    with open("dependency_tree.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("\nDependency visualization saved to:")
    print("dependency_tree.html")

    return doc


# --------------------------------------------------
# Constituency parser
# --------------------------------------------------

def constituency_parse(sentence):

    # Add Benepar only when needed
    if not nlp.has_pipe("benepar"):
        nlp.add_pipe(
            "benepar",
            config={"model": "benepar_en3"}
        )

    doc = nlp(sentence)

    print("\nCONSTITUENCY TREE:")
    print(constituency_tree(doc))

    return doc


# --------------------------------------------------
# Main
# --------------------------------------------------

def main():

    print("===================================")
    print("        NLP PARSER")
    print("===================================")

    sentence = input("\nEnter a sentence:\n> ")

    print("\nChoose parsing type:")
    print("1. Dependency parsing")
    print("2. Constituency parsing")

    choice = input("\nEnter 1 or 2:\n> ")

    if choice == "1":

        dependency_parse(sentence)

        # Open visualization automatically
        import webbrowser
        webbrowser.open("dependency_tree.html")

    elif choice == "2":

        constituency_parse(sentence)

    else:
        print("\nInvalid choice.")
        print("Please enter 1 or 2.")


if __name__ == "__main__":
    main()
