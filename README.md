# Sentence Parser NLP

A small Python project for exploring **dependency parsing** and **constituency parsing** using modern NLP tools.

The project takes a sentence from the user and can analyze it in two different ways:

- **Dependency parsing** — represents grammatical relationships as head → dependent connections.
- **Constituency parsing** — represents the sentence as a hierarchical phrase structure such as `Sentence → NP + VP`.

The project was built primarily as a learning and experimentation project around syntactic parsing.

---

## Features

### Dependency Parsing

The project uses **spaCy** to identify dependency relationships between words.

For example:

```text
The student submitted the assignment.
