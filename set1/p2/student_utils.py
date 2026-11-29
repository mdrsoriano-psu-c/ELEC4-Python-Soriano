
# Full Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P2 - Custom Module
# Date: November 29, 2026

from statistics import mean

PASSING_GRADE = 75


# Calculate the average grade.
def calculate_average(grades):
    return mean(grades)


# Find the highest grade.
def find_highest(grades):
    return max(grades)


# Find the lowest grade.
def find_lowest(grades):
    return min(grades)


# Determine the student's academic status.
def check_status(grades):
    if calculate_average(grades) >= PASSING_GRADE:
        return "PASSED"

    return "FAILED"
