import spacy
import benepar

# Load English NLP pipeline
nlp = spacy.load("en_core_web_sm")

# Add constituency parser
nlp.add_pipe("benepar", config={"model": "benepar_en3"})


def parse(sentence, mode="dependency"):
    """
    Parse a sentence using either dependency or constituency parsing.

    mode:
        "dependency"   -> returns (head, dependent, relation)
        "constituency" -> returns constituency tree
    """

    doc = nlp(sentence)

    if mode == "dependency":
        return [
            (token.head.text, token.text, token.dep_)
            for token in doc
            if token.dep_ != "ROOT"
        ]

    elif mode == "constituency":
        trees = [
            sent._.parse_string
            for sent in doc.sents
        ]
        return "\n".join(trees)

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
