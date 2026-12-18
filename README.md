<<<<<<< HEAD
﻿# Student Exam & Study Dataset - Dimensionality Reduction (PCA and LDA)

## Overview
This project shows dimensionality reduction on a made-up dataset of 150 students.
Each student has 4 scores (Quiz, Assignment, Mid_exam, Final_exam) and belongs to one of
3 performance levels (Low, Medium, High). The 4 scores are reduced to 2 components using:

- PCA (Principal Component Analysis) - unsupervised, does not use the level labels.
- LDA (Linear Discriminant Analysis) - supervised, uses the level labels.

## Files
- pca_lda_new.py - creates the data, runs PCA and LDA, and saves the plot.
- student_pca_vs_lda.png - side-by-side 2D plot of PCA and LDA.
- requirements.txt - Python packages needed.
- GITHUB_SUBMISSION.md - steps to upload this project to GitHub.
- .gitignore - files Git should ignore.

## How to run
```
pip install -r requirements.txt
python pca_lda_new.py
```

## Results
- The original data has 4 features. PCA and LDA both reduce it to 2 components.
- PCA keeps about 95% of the variance (PC 1 about 92%, PC 2 about 3%).
- PCA separates the three groups without using labels, because the four scores rise and fall together.
- LDA uses the labels and separates the groups slightly more clearly.
=======
# student-exam-pca-lda
>>>>>>> 7379d1364235216657c64332e0aceb51a4be4556
