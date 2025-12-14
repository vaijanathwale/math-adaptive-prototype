# Math Adventures – Adaptive Learning Prototype

A simple Python-based adaptive math learning system that adjusts question difficulty
based on user performance.

## Features
- Easy, Medium, and Hard difficulty levels
- Dynamic math question generation
- Tracks accuracy and response time
- Rule-based adaptive difficulty adjustment
- Console-based application

## Project Structure
math-adaptive-prototype/
├─ README.md
├─ requirements.txt
└─ src/
├─ main.py
├─ puzzle_generator.py
├─ tracker.py
└─ adaptive_engine.py


## Adaptive Logic
- High accuracy and fast response → increase difficulty
- Low accuracy → decrease difficulty
- Otherwise → keep same difficulty

## Approach
Rule-based adaptive logic is used to keep the prototype simple and explainable.