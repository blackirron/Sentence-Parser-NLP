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
