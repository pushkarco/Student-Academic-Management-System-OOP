# Problem Analysis Report

## Project Title
Student Academic Management System – Object-Oriented Software Development

## Problem Statement
Convert the procedural Student Management System into a modular object-oriented application that organises student records, subject marks, attendance and academic reports.

## Main Requirements
- Student management: add, search, update and delete.
- Marks management: enter marks, calculate averages and grades.
- Attendance management: record attendance and calculate percentages.
- Academic reports: combine student details, marks, grade and attendance.

## Proposed Classes
Person (abstract), Student, Subject, AcademicRecord (abstract), Examination, Attendance and AcademicSystem.

## Inputs and Outputs
Inputs: roll number, name, department, subject name, marks, attended sessions and total sessions. Outputs: student details, marks average, grade, attendance percentage and academic reports.

## Assumptions
- Roll numbers uniquely identify students.
- Marks are percentages from 0 to 100.
- Attendance counts are non-negative integers; attended sessions cannot exceed total sessions.
- Grade scale is A+ (90+), A (80+), B (70+), C (60+), D (50+), F (below 50). The assignment does not specify a scale, so these are implementation assumptions.
