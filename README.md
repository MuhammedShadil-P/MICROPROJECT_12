# 🏆 Top Three Quiz Scorers Using Merge Sort

## 📌 Project Overview

This project is developed as part of **Microproject 12: Top Three Quiz Scorers Using Merge Sort** for the subject *Algorithmic Thinking with Python*.

The project aims to identify and display the top three students based on their quiz scores. The program accepts student names and their corresponding quiz scores, sorts the records in descending order using the **Merge Sort algorithm**, and displays the three highest-scoring students.

The main objective is to demonstrate the practical application of the Divide and Conquer technique in sorting data efficiently.

## 👥 Team Members

This project was developed collaboratively as part of our academic microproject.

- Team Member 1: [MUHAMMED SHADIL P]
- Team Member 2: [MUHAMMED SAVAD AM]
- Team Member 3: [NEHREERA]
- Team Member 4: [SAKSHI]
- Team Member 5: [MUHAMMED SHAJAL K]
- Team Member 6: [MOHAMMED NABEEL K]

## 🎯 Problem Statement

A department conducts a short quiz and wants to announce the three students who achieved the highest scores.

The student records are initially entered in an unsorted order. The program must arrange these records in descending order according to their scores and display the top three students.

If two or more students have the same score, their original input order is maintained.

## 🚀 Features

- Accepts the number of students as input.
- Takes each student's name and quiz score.
- Uses the Merge Sort algorithm to sort student records.
- Sorts scores in descending order (highest to lowest).
- Displays the top three quiz scorers.
- Maintains the original input order when students have equal scores.
- Ensures that at least three student records are entered.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Algorithm:** Merge Sort
- **Problem-Solving Strategy:** Divide and Conquer
- **Data Structure:** Lists and Tuples

## ⚙️ How the Program Works

The program follows these steps:

1. Accepts the number of students.
2. Checks whether at least three students are entered.
3. Collects each student's name and quiz score.
4. Stores the records as tuples in a list.
5. Divides the list into two smaller halves.
6. Recursively sorts both halves using Merge Sort.
7. Merges the sorted halves in descending order of scores.
8. Displays the top three students with their scores.

## 🧠 Algorithm: Merge Sort

Merge Sort is a Divide and Conquer sorting algorithm.

It works in three main stages:

**1. Divide**

The list of student records is divided into two halves until each sublist contains one or zero elements.

**2. Conquer**

Each smaller sublist is recursively sorted.

**3. Merge**

The sorted sublists are combined into a single sorted list by comparing student scores.

In this project, the comparison is performed using:

```python
if left[i][1] >= right[j][1]:
```

This ensures that students with higher scores appear first. When scores are equal, the student appearing earlier in the original input is retained first.


## 📥 Sample Input

```text
Enter number of students: 5

Enter student name: Anu
Enter quiz score: 18

Enter student name: Binu
Enter quiz score: 25

Enter student name: Ciya
Enter quiz score: 21

Enter student name: Dinu
Enter quiz score: 25

Enter student name: Esha
Enter quiz score: 16
```

## 📤 Sample Output

```text
Top Three Quiz Scorers
----------------------
Binu - 25.0
Dinu - 25.0
Ciya - 21.0
```

Since Binu and Dinu have the same score, their original input order is maintained.

## 🧪 Test Cases

| Test Case | Input Condition | Expected Result |
|---|---|---|
| Normal Case | Four or more students with different scores | Displays the top three scorers |
| Equal Scores | Two or more students have equal scores | Maintains original input order for ties |
| Boundary Case | Exactly three students | Displays all three students |
| Invalid Case | Fewer than three students | Displays an error message |
| Reverse Order | Scores entered from highest to lowest | Correctly displays the top three |
| Unsorted Order | Scores entered in random order | Sorts and displays the correct ranking |

## ⏱️ Time and Space Complexity

Merge Sort has the following complexity:

| Complexity | Value | Description |
|---|---|---|
| Best Case | O(n log n) | Dividing and merging the records |
| Average Case | O(n log n) | Sorting records in general |
| Worst Case | O(n log n) | Sorting records in any input order |
| Space Complexity | O(n) | Additional space for merging and list slicing |

Here, **n** represents the number of students.

## 📚 Learning Outcomes

Through this microproject, we learned:

- How to implement the Merge Sort algorithm using Python.
- How the Divide and Conquer strategy works.
- How to use recursion for sorting.
- How to store related information using tuples and lists.
- How to sort records based on a particular value.
- How to handle students with equal quiz scores.
- How to analyze the time and space complexity of an algorithm.

## 🎓 Academic Details

- **Institution:** MEA Engineering College
- **Department:** Computer Science and Engineering
- **Subject:** Algorithmic Thinking with Python
- **Course Code:** UCEST105
- **Microproject:** 12 – Top Three Quiz Scorers Using Merge Sort

## 🏁 Conclusion

This project demonstrates how the Merge Sort algorithm can be used to solve a practical ranking problem efficiently.

By applying the Divide and Conquer strategy, the program successfully sorts student records in descending order and identifies the top three quiz scorers while maintaining the original order of students with equal scores.

The project helped us understand the importance of sorting algorithms, recursion, and efficient problem-solving techniques in Python.

---

**Developed with Python by our team ❤️**
