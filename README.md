Below is a repository-ready `README.md` that documents the project as it actually exists, including the progression across versions, dependency parsing, constituency parsing, the terminal visualizer, and the transition-based parser experiment. It avoids presenting experimental pieces as production features.

````markdown
# Sentence Parser NLP

A Python-based NLP project for exploring **syntactic parsing** through two complementary representations:

- **Dependency Parsing** — models grammatical relationships between individual words as head → dependent connections.
- **Constituency Parsing** — models how words are grouped into hierarchical grammatical phrases such as noun phrases (`NP`) and verb phrases (`VP`).

The project was developed incrementally as a hands-on exploration of sentence structure, dependency relations, constituency trees, parser visualization, and transition-based dependency parsing.

---

## Table of Contents

- [Overview](#overview)
- [What This Project Does](#what-this-project-does)
- [Why Two Types of Parsing](#why-two-types-of-parsing)
- [How the Parser Works](#how-the-parser-works)
- [Project Structure](#project-structure)
- [Version History](#version-history)
- [Main Parser](#main-parser)
- [Dependency Parsing](#dependency-parsing)
- [Constituency Parsing](#constituency-parsing)
- [Transition-Based Parsing](#transition-based-parsing)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Required Models](#required-models)
- [Running the Project](#running-the-project)
- [Example](#example)
- [Understanding the Output](#understanding-the-output)
- [Dependency vs Constituency Parsing](#dependency-vs-constituency-parsing)
- [Repository Development Path](#repository-development-path)
- [Current Limitations](#current-limitations)
- [Future Improvements](#future-improvements)
- [Troubleshooting](#troubleshooting)
- [Educational Purpose](#educational-purpose)
- [License](#license)

---

# Overview

Natural language is hierarchical and highly structured. A sentence is not simply a sequence of words: words form phrases, phrases interact with other phrases, and individual words participate in grammatical relationships.

This project explores that structure through two major forms of syntactic parsing.

Given:

```text
The student submitted the assignment.
````

a **dependency parser** may describe relationships such as:

```text
submitted → student
submitted → assignment
student → The
assignment → the
```

A **constituency parser** instead represents the phrase structure:

```text
Sentence
├── NP
│   ├── DT The
│   └── NN student
└── VP
    ├── VBD submitted
    └── NP
        ├── DT the
        └── NN assignment
```

The project provides both views and also contains a small implementation of transition-based dependency parsing to understand how dependency structures can be constructed incrementally.

---

# What This Project Does

The project currently supports three related goals.

## 1. Dependency Parsing

The main parser uses **spaCy** to determine:

* individual tokens
* part-of-speech information
* dependency relations
* head words
* dependent words

The relationships are represented conceptually as:

```text
HEAD → DEPENDENT
```

For example:

```text
submitted → student
```

means that `student` is dependent on `submitted`.

---

## 2. Constituency Parsing

The project uses **Benepar (Berkeley Neural Parser)** to construct phrase-structure trees.

For example:

```text
Sentence
├── NP
│   ├── DT The
│   └── NN student
└── VP
    ├── VBD submitted
    └── NP
        ├── DT the
        └── NN assignment
```

This representation emphasizes phrase grouping rather than direct word-to-word dependencies.

---

## 3. Transition-Based Dependency Parsing

The repository also contains `parser_transition.py`, a separate implementation used to understand the mechanics of a transition-based parser.

It maintains:

```text
Stack
Buffer
Dependencies
```

and applies:

```text
SHIFT
LEFT-ARC
RIGHT-ARC
```

This provides a bridge between linguistic dependency structures and an actual parsing algorithm.

---

# Why Two Types of Parsing?

Dependency parsing and constituency parsing answer different questions.

## Dependency Parsing

Dependency parsing asks:

> Which word depends on which other word?

For example:

```text
       submitted
       /        \
   student    assignment
```

This directly represents grammatical dependencies between words.

---

## Constituency Parsing

Constituency parsing asks:

> How are words grouped into larger grammatical units?

For example:

```text
Sentence
├── NP
│   ├── The
│   └── student
└── VP
    ├── submitted
    └── NP
        ├── the
        └── assignment
```

The two representations are therefore **complementary**, rather than two ways of printing exactly the same structure.

---

# How the Parser Works

The current system uses pretrained NLP models rather than implementing a full statistical or neural parser from scratch.

The high-level pipeline is:

```text
User enters sentence
        │
        ▼
   NLP Pipeline
        │
        ├───────────────┐
        │               │
        ▼               ▼
 Dependency          Constituency
 Parsing              Parsing
        │               │
        ▼               ▼
     spaCy            Benepar
        │               │
        ▼               ▼
 Head/dependent      Phrase tree
 relationships
```

The dependency path is handled by spaCy.

The constituency path is handled by Benepar.

---

# Project Structure

The repository currently contains several implementations developed in sequence.

```text
Sentence-Parser-NLP/
│
├── parsing.py
├── parsing1.01.py
├── parsing1.02.py
├── parsing1.03.py
│
├── parser_transition.py
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

# Version History

The numbered parser files are intentionally retained because the project was developed incrementally.

They show how the implementation evolved rather than representing unrelated programs.

---

## `parsing1.01.py`

The initial parser.

This version establishes the core interface:

```python
parse(sentence, mode)
```

where:

```text
mode = dependency
```

or:

```text
mode = constituency
```

Dependency parsing returns head/dependent information.

Constituency parsing returns Benepar's bracketed tree representation.

This version is deliberately simple and is useful for understanding the basic parser pipeline.

---

## `parsing1.02.py`

The second version improves the constituency representation.

Instead of displaying Benepar's raw bracket notation:

```text
(S (NP ...) (VP ...))
```

the parser converts the structure into a readable tree:

```text
Sentence
├── NP
│   ├── DT The
│   └── NN student
└── VP
    └── ...
```

This makes the constituency structure easier to inspect directly in the terminal.

---

## `parsing1.03.py`

The third version introduces a more user-oriented interface.

The user can:

1. enter a sentence,
2. select a parsing type,
3. run the parser.

Dependency parsing in this version uses spaCy's `displacy` visualization and writes the generated visualization to:

```text
dependency_tree.html
```

The browser-based visualization provides a graphical representation of dependency arcs.

---

## `parsing.py`

`parsing.py` is the current main implementation.

It moves the dependency visualization into the terminal and provides an interactive loop.

The user can repeatedly:

```text
Enter sentence
      ↓
Choose parsing type
      ↓
View result
      ↓
Parse another sentence
      ↓
Quit
```

The current implementation also loads Benepar only when constituency parsing is requested, rather than loading the constituency parser unnecessarily for a dependency-only request.

---

# Main Parser

Run the current implementation with:

```bash
python3 parsing.py
```

The application presents an interactive prompt.

Example:

```text
============================================================
                 NLP PARSER
============================================================

Enter a sentence (or type 'q' to quit):
>
```

After entering a sentence:

```text
Choose parsing type:
1. Dependency parsing
2. Constituency parsing
q. Quit
```

---

# Dependency Parsing

When dependency parsing is selected, the parser performs two related tasks.

## Dependency Relationship Output

The parser can display the underlying word relationships in the form:

```text
HEAD → DEPENDENT
```

For example:

```text
submitted → student
submitted → assignment
student → The
assignment → the
submitted → yesterday
```

This representation is useful for understanding the structure before looking at the visualization.

---

## Terminal Visualization

The current implementation also draws dependency arcs directly in the terminal.

Instead of opening a browser, the parser uses Unicode box-drawing characters such as:

```text
╭ ─ ╮
│
↓
```

to approximate the arc-based dependency visualization commonly used by graphical dependency parsers.

The purpose is readability rather than graphical fidelity.

---

# Constituency Parsing

When constituency parsing is selected, the parser loads the Benepar model and produces a hierarchical phrase tree.

For example:

```text
Sentence
├── NP
│   ├── DT The
│   └── NN student
└── VP
    ├── VBD submitted
    ├── NP
    │   ├── DT the
    │   └── NN assignment
    └── NP
        └── NN yesterday
```

Each internal node represents a constituent.

Examples:

```text
NP = Noun Phrase
VP = Verb Phrase
PP = Prepositional Phrase
```

Leaf nodes contain part-of-speech tags and the corresponding word.

For example:

```text
DT The
NN student
VBD submitted
```

---

# Transition-Based Parsing

`parser_transition.py` is a separate learning implementation.

Rather than asking spaCy for an already-computed dependency tree, it models how a transition-based dependency parser constructs a tree step by step.

The parser state contains:

```text
Stack
Buffer
Dependencies
```

Initially:

```text
Stack:
[ROOT]

Buffer:
[word1, word2, word3, ...]

Dependencies:
[]
```

---

## SHIFT

`SHIFT` takes the first item from the buffer and pushes it onto the stack.

Example:

```text
Before:

Stack  = [ROOT]
Buffer = [I, go]

After SHIFT:

Stack  = [ROOT, I]
Buffer = [go]
```

---

## LEFT-ARC

For:

```text
[..., A, B]
```

LEFT-ARC creates:

```text
B → A
```

and removes `A` from the stack.

For example:

```text
[ROOT, I, go]
```

produces:

```text
go → I
```

and becomes:

```text
[ROOT, go]
```

---

## RIGHT-ARC

For:

```text
[..., A, B]
```

RIGHT-ARC creates:

```text
A → B
```

and removes `B`.

For example:

```text
[ROOT, go]
```

produces:

```text
ROOT → go
```

and becomes:

```text
[ROOT]
```

---

# Example

Consider:

```text
I go
```

A simple dependency structure is:

```text
go → I
ROOT → go
```

A corresponding transition sequence is:

```text
SHIFT
SHIFT
LEFT-ARC
RIGHT-ARC
```

The parser therefore moves through:

```text
[ROOT]
   ↓ SHIFT

[ROOT, I]
   ↓ SHIFT

[ROOT, I, go]
   ↓ LEFT-ARC

[ROOT, go]
   ↓ RIGHT-ARC

[ROOT]
```

This illustrates the relationship between:

```text
dependency structure
        ↕
transition sequence
```

---

# Technologies Used

## Python

The project is implemented entirely in Python.

---

## spaCy

spaCy provides the main dependency parsing pipeline.

It is used for:

* tokenization
* part-of-speech information
* dependency parsing
* dependency visualization in the earlier implementation

The English model used is:

```text
en_core_web_sm
```

---

## Benepar

Benepar stands for **Berkeley Neural Parser**.

It is used for constituency parsing.

The model used in this project is:

```text
benepar_en3
```

---

## PyTorch

Benepar uses PyTorch internally.

The project does not directly implement its parser using PyTorch, but PyTorch is part of Benepar's neural-model dependency stack.

---

## Transformers

Benepar uses Transformer-based components internally.

The project currently constrains Transformers to version 4.x:

```text
transformers<5
```

This is required for compatibility with the Benepar setup used by the project.

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/blackirron/Sentence-Parser-NLP.git
cd Sentence-Parser-NLP
```

---

## 2. Create a virtual environment

A virtual environment is recommended so that the parser's dependencies remain isolated from other Python projects.

On Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

---

## 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

The project's direct requirements are:

```text
spacy
benepar
transformers<5
```

Other packages such as PyTorch and related libraries are installed as dependencies.

---

# Required Models

Installing the Python packages is not enough. The pretrained language and parsing models must also be downloaded.

## spaCy English model

Run:

```bash
python3 -m spacy download en_core_web_sm
```

---

## Benepar English constituency model

Run:

```bash
python3 -c "import benepar; benepar.download('benepar_en3')"
```

---

# Running the Project

After installation:

```bash
python3 parsing.py
```

---

## Dependency parsing example

Input:

```text
The student submitted the assignment yesterday.
```

Select:

```text
1. Dependency parsing
```

The parser produces dependency relationships and a terminal visualization.

---

## Constituency parsing example

Using the same sentence:

```text
The student submitted the assignment yesterday.
```

select:

```text
2. Constituency parsing
```

The parser produces a hierarchical tree.

---

# Understanding the Output

## Dependency Output

A relationship such as:

```text
submitted → student
```

means:

```text
submitted
    │
    └── student
```

The word on the left is the **head**.

The word on the right is the **dependent**.

---

## Constituency Output

A structure such as:

```text
NP
├── DT The
└── NN student
```

means that:

```text
The student
```

forms a noun phrase.

The internal structure is represented independently of the direct head/dependent relationships shown by dependency parsing.

---

# Dependency vs Constituency

The same sentence can therefore be represented in two different but related ways.

## Dependency representation

```text
          submitted
          /        \
      student    assignment
         |           |
        The         the
```

Focus:

```text
word-to-word relationships
```

---

## Constituency representation

```text
Sentence
├── NP
│   ├── The
│   └── student
└── VP
    ├── submitted
    └── NP
        ├── the
        └── assignment
```

Focus:

```text
phrase structure
```

---

# Repository Development Path

The project was intentionally developed in stages.

```text
parsing1.01.py
      │
      ▼
Basic dependency + constituency parsing

      │
      ▼

parsing1.02.py
      │
      ▼
Readable constituency tree

      │
      ▼

parsing1.03.py
      │
      ▼
Interactive parser + browser visualization

      │
      ▼

parsing.py
      │
      ▼
Interactive terminal parser
```

Alongside this progression:

```text
parser_transition.py
```

was developed as a separate experiment to understand transition-based dependency parsing.

This separation is useful because:

* the main parser uses pretrained NLP models;
* the transition parser demonstrates parsing mechanics explicitly.

---

# Current Limitations

This project is primarily an educational and experimental implementation.

Current limitations include:

### Terminal visualization

The dependency visualization uses Unicode characters rather than true graphical curves.

Very long sentences can therefore become wide and harder to read.

### Pretrained models

The project relies on pretrained spaCy and Benepar models.

The parser does not train a syntactic model itself.

### Multiple sentences

The constituency visualization is currently optimized for sentence-level input rather than being a full document parsing system.

### Experimental version files

The repository intentionally contains the intermediate `parsing1.*` files.

They are useful for tracking development but are not intended to be treated as separate production applications.

---

# Future Improvements

Possible next steps include:

## Better Dependency Visualization

Improve arc routing so that long-distance dependencies remain readable even for large sentences.

---

## Dependency Tree Export

Add support for exporting dependency structures as:

```text
JSON
CSV
CoNLL
```

---

## Automatic Transition Generation

Given a dependency tree, generate the corresponding:

```text
SHIFT
LEFT-ARC
RIGHT-ARC
```

sequence.

This would connect the pretrained dependency parser directly to the transition-based parser experiment.

---

## Interactive Comparison

Allow users to display both representations for the same sentence:

```text
Dependency tree
       +
Constituency tree
```

side by side.

---

## Better CLI

Replace the simple input loop with a proper command-line interface, for example:

```bash
python parsing.py --mode dependency --sentence "I went home."
```

---

## Web Interface

A future version could provide a browser-based interface with interactive dependency and constituency trees.

---

# Educational Purpose

This repository was created primarily to build intuition around syntactic structure and parsing.

The project connects several layers of NLP:

```text
Natural language
      ↓
Tokenization
      ↓
Part-of-speech information
      ↓
Dependency parsing
      ↓
Constituency parsing
      ↓
Transition-based parsing
      ↓
Visualization
```

In particular, the project helps demonstrate the difference between:

```text
"What depends on what?"
```

and:

```text
"How is the sentence grouped into phrases?"
```

It also provides a practical way to move from a dependency tree to the mechanics of a transition-based parser.

---

# Troubleshooting

## spaCy cannot find `en_core_web_sm`

If you see:

```text
[E050] Can't find model 'en_core_web_sm'
```

run:

```bash
python3 -m spacy download en_core_web_sm
```

---

## Benepar cannot find `benepar_en3`

If you see:

```text
Resource 'benepar_en3' not found
```

run:

```bash
python3 -c "import benepar; benepar.download('benepar_en3')"
```

---

## Transformers compatibility error

If Benepar produces an error involving:

```text
T5Tokenizer
```

or:

```text
build_inputs_with_special_tokens
```

check the Transformers version:

```bash
python3 -c "import transformers; print(transformers.__version__)"
```

The project currently requires:

```text
Transformers 4.x
```

Install the compatible range with:

```bash
pip install "transformers<5"
```

---

# License

This project is released under the MIT License.

See [`LICENSE`](LICENSE) for the full license text.

---

# Author

**Samir Pravin Nimgade**

Sentence Parser NLP
2026

```

This README is deliberately centered around the actual repository progression and current capabilities rather than turning the project into something it is not. It also documents the distinction between the pretrained parser (`parsing.py`) and the educational transition parser (`parser_transition.py`). The uploaded files support that separation: the main parser uses spaCy/Benepar and terminal visualization, while `parser_transition.py` explicitly implements `SHIFT`, `LEFT-ARC`, and `RIGHT-ARC`. :contentReference[oaicite:0]{index=0} :contentReference[oaicite:1]{index=1} :contentReference[oaicite:2]{index=2}
```
