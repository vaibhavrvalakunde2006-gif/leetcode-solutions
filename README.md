# LeetCode Solutions

A collection of my accepted LeetCode solutions, written in **C++** and **Python** and organized by topic. I use this repository to keep my solutions searchable, review common data structures and algorithms, and track my problem-solving progress.

<p align="left">
  <a href="https://leetcode.com/u/vaibhavrvalakunde2006-gif/">LeetCode Profile</a> ·
  <a href="https://github.com/vaibhavrvalakunde2006-gif">GitHub Profile</a>
</p>

## Repository at a glance

| Detail | Count / Information |
|---|---:|
| Solutions tracked | **53** |
| C++ solutions | **35** |
| Python solutions | **18** |
| Languages | C++, Python |
| Organization | Topic-based folders |
| Submission history | `solved-problems.csv` |

The counts above reflect the solution source files currently committed to this repository.

## Contents

- [Solutions index](#solutions-index)
- [Languages and topics](#languages-and-topics)
- [Repository structure](#repository-structure)
- [Submission history](#submission-history)
- [How to use this repository](#how-to-use-this-repository)
- [Maintaining the collection](#maintaining-the-collection)

## Solutions index

Each problem links to its LeetCode statement and its solution file in this repository.

| # | Problem | Difficulty | Topic | Language | Solution |
|---:|---|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Hashing | C++ | [View](Hashing/0001-two-sum.cpp) |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Linked List | C++ | [View](Linked-List/0002-add-two-numbers.cpp) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Sliding Window | C++ | [View](Sliding-Window/0003-longest-substring-without-repeating-characters.cpp) |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | Binary Search | C++ | [View](Binary-Search/0004-median-of-two-sorted-arrays.cpp) |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | Strings | C++ | [View](Strings/0005-longest-palindromic-substring.cpp) |
| 6 | [Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion/) | Medium | Strings | C++ | [View](Strings/0006-zigzag-conversion.cpp) |
| 7 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/) | Medium | Math | C++ | [View](Math/0007-reverse-integer.cpp) |
| 8 | [String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/) | Medium | Strings | C++ | [View](Strings/0008-string-to-integer-atoi.cpp) |
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | Easy | Math | C++ | [View](Math/0009-palindrome-number.cpp) |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | Dynamic Programming | C++ | [View](Dynamic-Programming/0010-regular-expression-matching.cpp) |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | Two Pointers | C++ | [View](Two-Pointers/0011-container-with-most-water.cpp) |
| 12 | [Integer to Roman](https://leetcode.com/problems/integer-to-roman/) | Medium | Strings | C++ | [View](Strings/0012-integer-to-roman.cpp) |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Strings | C++ | [View](Strings/0013-roman-to-integer.cpp) |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | Strings | C++ | [View](Strings/0014-longest-common-prefix.cpp) |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | Two Pointers | C++ | [View](Arrays/0015-3sum.cpp) |
| 16 | [3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Medium | Two Pointers | C++ | [View](Two-Pointers/0016-3sum-closest.cpp) |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | Backtracking | C++ | [View](Backtracking/0017-letter-combinations-of-a-phone-number.cpp) |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Heap | C++ | [View](Heap/0023-merge-k-sorted-lists.cpp) |
| 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | Linked List | C++ | [View](Linked-List/0025-reverse-nodes-in-k-group.cpp) |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two Pointers | C++ | [View](Two-Pointers/0125-valid-palindrome.cpp) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Hashing | C++ | [View](Hashing/0217-contains-duplicate.cpp) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Hashing | C++ | [View](Hashing/0242-valid-anagram.cpp) |
| 453 | [Minimum Moves to Equal Array Elements](https://leetcode.com/problems/minimum-moves-to-equal-array-elements/) | Easy | Arrays | C++ | [View](Arrays/0453-minimum-moves-to-equal-array-elements.cpp) |
| 462 | [Minimum Moves to Equal Array Elements II](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/) | Medium | Sorting | C++ | [View](Arrays/0462-minimum-moves-ii.cpp) |
| 1201 | [Ugly Number III](https://leetcode.com/problems/ugly-number-iii/) | Medium | Math | Python | [View](Python/1201-ugly-number-iii.py) |
| 1202 | [Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps/) | Medium | Union Find | Python | [View](Python/1202-smallest-string-with-swaps.py) |
| 1267 | [Count Servers that Communicate](https://leetcode.com/problems/count-servers-that-communicate/) | Medium | Arrays | Python | [View](Python/1267-count-servers-that-communicate.py) |
| 1352 | [Product of the Last K Numbers](https://leetcode.com/problems/product-of-the-last-k-numbers/) | Medium | Arrays | C++ | [View](Arrays/1352-product-of-the-last-k-numbers.cpp) |
| 1357 | [Apply Discount Every n Orders](https://leetcode.com/problems/apply-discount-every-n-orders/) | Medium | Design | Python | [View](Python/1357-apply-discount-every-n-orders.py) |
| 1385 | [Find the Distance Value Between Two Arrays](https://leetcode.com/problems/find-the-distance-value-between-two-arrays/) | Easy | Arrays | Python | [View](Python/1385-find-the-distance-value-between-two-arrays.py) |
| 1524 | [Number of Sub-arrays With Odd Sum](https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/) | Medium | Prefix Sum | C++ | [View](Prefix-Sum/1524-number-of-sub-arrays-with-odd-sum.cpp) |
| 1606 | [Find Servers That Handled Most Number of Requests](https://leetcode.com/problems/find-servers-that-handled-most-number-of-requests/) | Hard | Heap / Fenwick Tree | Python | [View](Python/1606-find-servers-that-handled-most-number-of-requests.py) |
| 1882 | [Process Tasks Using Servers](https://leetcode.com/problems/process-tasks-using-servers/) | Medium | Heap | Python | [View](Python/1882-process-tasks-using-servers.py) |
| 2076 | [Process Restricted Friend Requests](https://leetcode.com/problems/process-restricted-friend-requests/) | Hard | Union Find | Python | [View](Python/2076-process-restricted-friend-requests.py) |
| 2124 | [Check if All A's Appears Before All B's](https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/) | Easy | Strings | C++ | [View](Strings/2124-check-if-all-as-appears-before-all-bs.cpp) |
| 2243 | [Calculate Digit Sum of a String](https://leetcode.com/problems/calculate-digit-sum-of-a-string/) | Easy | Strings | C++ | [View](Strings/2243-calculate-digit-sum-of-a-string.cpp) |
| 2567 | [Minimum Score by Changing Two Elements](https://leetcode.com/problems/minimum-score-by-changing-two-elements/) | Medium | Sorting | C++ | [View](Sorting/2567-minimum-score-by-changing-two-elements.cpp) |
| 2747 | [Count Zero Request Servers](https://leetcode.com/problems/count-zero-request-servers/) | Medium | Sliding Window | Python | [View](Python/2747-count-zero-request-servers.py) |
| 2911 | [Minimum Changes to Make K Semi-palindromes](https://leetcode.com/problems/minimum-changes-to-make-k-semi-palindromes/) | Hard | Dynamic Programming | C++ | [View](Dynamic-Programming/2911-minimum-changes-to-make-k-semi-palindromes.cpp) |
| 2914 | [Minimum Number of Changes to Make Binary String Beautiful](https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/) | Medium | Strings | C++ | [View](Strings/2914-minimum-number-of-changes-to-make-binary-string-beautiful.cpp) |
| 3041 | [Maximize Consecutive Elements in an Array After Modification](https://leetcode.com/problems/maximize-consecutive-elements-in-an-array-after-modification/) | Medium | Arrays | C++ | [View](Arrays/3041-maximize-consecutive-elements-after-modification.cpp) |
| 3105 | [Longest Strictly Increasing or Strictly Decreasing Subarray](https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/) | Easy | Arrays | Python | [View](Arrays/3105-longest-strictly-increasing-or-strictly-decreasing-subarray.py) |
| 3331 | [Find Subtree Sizes After Changes](https://leetcode.com/problems/find-subtree-sizes-after-changes/) | Medium | Trees | C++ | [View](Trees/3331-find-subtree-sizes-after-changes.cpp) |
| 3360 | [Stone Removal Game](https://leetcode.com/problems/stone-removal-game/) | Easy | Game Theory | Python | [View](Python/3360-stone-removal-game.py) |
| 3364 | [Minimum Positive Sum Subarray](https://leetcode.com/problems/minimum-positive-sum-subarray/) | Easy | Arrays | Python | [View](Python/3364-minimum-positive-sum-subarray.py) |
| 3411 | [Maximum Subarray With Equal Products](https://leetcode.com/problems/maximum-subarray-with-equal-products/) | Easy | Arrays | C++ | [View](Arrays/3411-maximum-subarray-with-equal-products.cpp) |
| 3420 | [Count Non-Decreasing Subarrays After K Operations](https://leetcode.com/problems/count-non-decreasing-subarrays-after-k-operations/) | Hard | Sliding Window | Python | [View](Python/3420-count-non-decreasing-subarrays-after-k-operations.py) |
| 3505 | [Minimum Operations to Make Elements Within K Subarrays Equal](https://leetcode.com/problems/minimum-operations-to-make-elements-within-k-subarrays-equal/) | Hard | Sliding Window / DP | Python | [View](Python/3505-minimum-operations-to-make-elements-within-k-subarrays-equal.py) |
| 3693 | [Climbing Stairs II](https://leetcode.com/problems/climbing-stairs-ii/) | Medium | Dynamic Programming | Python | [View](Dynamic-Programming/3693-climbing-stairs-ii.py) |
| 3789 | [Minimum Cost to Acquire Required Items](https://leetcode.com/problems/minimum-cost-to-acquire-required-items/) | Medium | Math | Python | [View](Python/3789-minimum-cost-to-acquire-required-items.py) |
| 3934 | [Smallest Unique Subarray](https://leetcode.com/problems/smallest-unique-subarray/) | TBD | Arrays | C++ | [View](Arrays/3934-smallest-unique-subarray.cpp) |
| 3946 | [Maximum Number of Items From Sale I](https://leetcode.com/problems/maximum-number-of-items-from-sale-i/) | Medium | Dynamic Programming | Python | [View](Python/3946-maximum-number-of-items-from-sale-i.py) |
| 3947 | [Maximum Number of Items From Sale II](https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/) | Medium | Greedy / Number Theory | Python | [View](Python/3947-maximum-number-of-items-from-sale-ii.py) |


68 | [Text Justification](https://leetcode.com/problems/text-justification/) | Hard | Greedy / Strings | Python | [View](Python/text-justification.py)
1203 | [Sort Items by Groups Respecting Dependencies](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/) | Hard | Graph / Topological Sort | Python | [View](Python/sort-items-by-groups-respecting-dependencies.py)
## Languages and topics

### Languages

- **C++** — 35 solutions
- **Python** — 18 solutions

### Topic folders

The solutions are grouped into these topic folders:

- Arrays
- Backtracking
- Binary Search
- Dynamic Programming
- Hashing
- Heap
- Linked List
- Math
- Prefix Sum
- Sliding Window
- Sorting
- Strings
- Trees
- Two Pointers

The `Python/` directory contains additional Python solutions that are grouped by language rather than by topic.

## Repository structure

```text
leetcode-solutions/
├── Arrays/
├── Backtracking/
├── Binary-Search/
├── Dynamic-Programming/
├── Hashing/
├── Heap/
├── Linked-List/
├── Math/
├── Prefix-Sum/
├── Python/
├── Sliding-Window/
├── Sorting/
├── Strings/
├── Trees/
├── Two-Pointers/
├── solved-problems.csv
└── README.md
```

## Submission history

[`solved-problems.csv`](solved-problems.csv) is the structured submission log. It records the problem title, LeetCode slug, submission timestamp, problem number, difficulty, solution file path, and submission date where available.

The solutions index above is the main browsing page; the CSV is provided for filtering, sorting, and keeping submission metadata.

## How to use this repository

1. Browse the [solutions index](#solutions-index).
2. Open the linked source file for the problem you want to review.
3. Open the corresponding [LeetCode problem](https://leetcode.com/problemset/) to read the statement and constraints.
4. Use the code as a reference for studying the approach and implementation.

These files are LeetCode solution submissions, not a single standalone application. Some files may rely on LeetCode-provided classes or function signatures.

## Maintaining the collection

When adding a new accepted solution:

1. Add the source file to the appropriate topic folder, or to `Python/` when using the language-based layout.
2. Add one row to the solutions index with the problem number, title, difficulty, topic, language, and source path.
3. Add or update the corresponding record in `solved-problems.csv`, including the submission timestamp and date when available.
4. Keep file names consistent: problem number followed by a short, descriptive problem slug.

---

*This repository is a personal record of LeetCode practice. The index and counts are updated as solutions are added.*
