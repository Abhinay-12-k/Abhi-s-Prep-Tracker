import json
import re

with open("data.js", "r", encoding="utf-8") as f:
    content = f.read()

json_str = content.replace("const PROBLEMS = ", "").strip()
if json_str.endswith(";"):
    json_str = json_str[:-1]

problems = json.loads(json_str)
old_total = len(problems)

new_problems = [
    # Trees
    {"id": "new_094", "sheet": "DSA Sheet", "topic": "Trees", "title": "Binary Tree Inorder Traversal", "difficulty": "Easy", "code": None, "exampleInput": "root = [1,null,2,3]", "exampleOutput": "[1,3,2]", "leetcodeUrl": "https://leetcode.com/problems/binary-tree-inorder-traversal/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_100", "sheet": "DSA Sheet", "topic": "Trees", "title": "Same Tree", "difficulty": "Easy", "code": None, "exampleInput": "p = [1,2,3], q = [1,2,3]", "exampleOutput": "true", "leetcodeUrl": "https://leetcode.com/problems/same-tree/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_101", "sheet": "DSA Sheet", "topic": "Trees", "title": "Symmetric Tree", "difficulty": "Easy", "code": None, "exampleInput": "root = [1,2,2,3,4,4,3]", "exampleOutput": "true", "leetcodeUrl": "https://leetcode.com/problems/symmetric-tree/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_104", "sheet": "DSA Sheet", "topic": "Trees", "title": "Maximum Depth of Binary Tree", "difficulty": "Easy", "code": None, "exampleInput": "root = [3,9,20,null,null,15,7]", "exampleOutput": "3", "leetcodeUrl": "https://leetcode.com/problems/maximum-depth-of-binary-tree/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_108", "sheet": "DSA Sheet", "topic": "Trees", "title": "Convert Sorted Array to Binary Search Tree", "difficulty": "Easy", "code": None, "exampleInput": "nums = [-10,-3,0,5,9]", "exampleOutput": "[0,-3,9,-10,null,5]", "leetcodeUrl": "https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_110", "sheet": "DSA Sheet", "topic": "Trees", "title": "Balanced Binary Tree", "difficulty": "Easy", "code": None, "exampleInput": "root = [3,9,20,null,null,15,7]", "exampleOutput": "true", "leetcodeUrl": "https://leetcode.com/problems/balanced-binary-tree/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_112", "sheet": "DSA Sheet", "topic": "Trees", "title": "Path Sum", "difficulty": "Easy", "code": None, "exampleInput": "root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22", "exampleOutput": "true", "leetcodeUrl": "https://leetcode.com/problems/path-sum/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_144", "sheet": "DSA Sheet", "topic": "Trees", "title": "Binary Tree Preorder Traversal", "difficulty": "Easy", "code": None, "exampleInput": "root = [1,null,2,3]", "exampleOutput": "[1,2,3]", "leetcodeUrl": "https://leetcode.com/problems/binary-tree-preorder-traversal/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_145", "sheet": "DSA Sheet", "topic": "Trees", "title": "Binary Tree Postorder Traversal", "difficulty": "Easy", "code": None, "exampleInput": "root = [1,null,2,3]", "exampleOutput": "[3,2,1]", "leetcodeUrl": "https://leetcode.com/problems/binary-tree-postorder-traversal/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_226", "sheet": "DSA Sheet", "topic": "Trees", "title": "Invert Binary Tree", "difficulty": "Easy", "code": None, "exampleInput": "root = [4,2,7,1,3,6,9]", "exampleOutput": "[4,7,2,9,6,3,1]", "leetcodeUrl": "https://leetcode.com/problems/invert-binary-tree/", "tryItLabel": "Try on LeetCode"},

    # Dynamic Programming
    {"id": "new_122", "sheet": "DSA Sheet", "topic": "Dynamic Programming", "title": "Best Time to Buy and Sell Stock II", "difficulty": "Medium", "code": None, "exampleInput": "prices = [7,1,5,3,6,4]", "exampleOutput": "7", "leetcodeUrl": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_300", "sheet": "DSA Sheet", "topic": "Dynamic Programming", "title": "Longest Increasing Subsequence", "difficulty": "Medium", "code": None, "exampleInput": "nums = [10,9,2,5,3,7,101,18]", "exampleOutput": "4", "leetcodeUrl": "https://leetcode.com/problems/longest-increasing-subsequence/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_1922", "sheet": "DSA Sheet", "topic": "Dynamic Programming", "title": "Count Good Numbers", "difficulty": "Medium", "code": None, "exampleInput": "n = 4", "exampleOutput": "400", "leetcodeUrl": "https://leetcode.com/problems/count-good-numbers/", "tryItLabel": "Try on LeetCode"},

    # Bit Manipulation
    {"id": "new_190", "sheet": "DSA Sheet", "topic": "Bit Manipulation", "title": "Reverse Bits", "difficulty": "Easy", "code": None, "exampleInput": "n = 00000010100101000001111010011100", "exampleOutput": "964176192", "leetcodeUrl": "https://leetcode.com/problems/reverse-bits/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_191", "sheet": "DSA Sheet", "topic": "Bit Manipulation", "title": "Number of 1 Bits", "difficulty": "Easy", "code": None, "exampleInput": "n = 11", "exampleOutput": "3", "leetcodeUrl": "https://leetcode.com/problems/number-of-1-bits/", "tryItLabel": "Try on LeetCode"},

    # Math
    {"id": "new_202", "sheet": "DSA Sheet", "topic": "Math", "title": "Happy Number", "difficulty": "Easy", "code": None, "exampleInput": "n = 19", "exampleOutput": "true", "leetcodeUrl": "https://leetcode.com/problems/happy-number/", "tryItLabel": "Try on LeetCode"},

    # Arrays
    {"id": "new_042", "sheet": "DSA Sheet", "topic": "Arrays", "title": "Trapping Rain Water", "difficulty": "Hard", "code": None, "exampleInput": "height = [0,1,0,2,1,0,1,3,2,1,2,1]", "exampleOutput": "6", "leetcodeUrl": "https://leetcode.com/problems/trapping-rain-water/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_054b", "sheet": "DSA Sheet", "topic": "Arrays", "title": "Spiral Matrix", "difficulty": "Medium", "code": None, "exampleInput": "matrix = [[1,2,3],[4,5,6],[7,8,9]]", "exampleOutput": "[1,2,3,6,9,8,7,4,5]", "leetcodeUrl": "https://leetcode.com/problems/spiral-matrix/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_073b", "sheet": "DSA Sheet", "topic": "Arrays", "title": "Set Matrix Zeroes", "difficulty": "Medium", "code": None, "exampleInput": "matrix = [[1,1,1],[1,0,1],[1,1,1]]", "exampleOutput": "[[1,0,1],[0,0,0],[1,0,1]]", "leetcodeUrl": "https://leetcode.com/problems/set-matrix-zeroes/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_134", "sheet": "DSA Sheet", "topic": "Arrays", "title": "Gas Station", "difficulty": "Medium", "code": None, "exampleInput": "gas = [1,2,3,4,5], cost = [3,4,5,1,2]", "exampleOutput": "3", "leetcodeUrl": "https://leetcode.com/problems/gas-station/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_485", "sheet": "DSA Sheet", "topic": "Arrays", "title": "Max Consecutive Ones", "difficulty": "Easy", "code": None, "exampleInput": "nums = [1,1,0,1,1,1]", "exampleOutput": "3", "leetcodeUrl": "https://leetcode.com/problems/max-consecutive-ones/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_2149", "sheet": "DSA Sheet", "topic": "Arrays", "title": "Rearrange Array Elements by Sign", "difficulty": "Medium", "code": None, "exampleInput": "nums = [3,1,-2,-5,2,-4]", "exampleOutput": "[3,-2,1,-5,2,-4]", "leetcodeUrl": "https://leetcode.com/problems/rearrange-array-elements-by-sign/", "tryItLabel": "Try on LeetCode"},

    # Strings
    {"id": "new_008", "sheet": "DSA Sheet", "topic": "Strings", "title": "String to Integer (atoi)", "difficulty": "Medium", "code": None, "exampleInput": "s = \"42\"", "exampleOutput": "42", "leetcodeUrl": "https://leetcode.com/problems/string-to-integer-atoi/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_012", "sheet": "DSA Sheet", "topic": "Strings", "title": "Integer to Roman", "difficulty": "Medium", "code": None, "exampleInput": "num = 3749", "exampleOutput": "\"MMMDCCXLIX\"", "leetcodeUrl": "https://leetcode.com/problems/integer-to-roman/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_013", "sheet": "DSA Sheet", "topic": "Strings", "title": "Roman to Integer", "difficulty": "Easy", "code": None, "exampleInput": "s = \"LVIII\"", "exampleOutput": "58", "leetcodeUrl": "https://leetcode.com/problems/roman-to-integer/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_067", "sheet": "DSA Sheet", "topic": "Strings", "title": "Add Binary", "difficulty": "Easy", "code": None, "exampleInput": "a = \"11\", b = \"1\"", "exampleOutput": "\"100\"", "leetcodeUrl": "https://leetcode.com/problems/add-binary/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_171b", "sheet": "DSA Sheet", "topic": "Strings", "title": "Excel Sheet Column Number", "difficulty": "Easy", "code": None, "exampleInput": "columnTitle = \"AB\"", "exampleOutput": "28", "leetcodeUrl": "https://leetcode.com/problems/excel-sheet-column-number/", "tryItLabel": "Try on LeetCode"},
    {"id": "new_1781", "sheet": "DSA Sheet", "topic": "Strings", "title": "Sum of Beauty of All Substrings", "difficulty": "Medium", "code": None, "exampleInput": "s = \"aabcbaa\"", "exampleOutput": "17", "leetcodeUrl": "https://leetcode.com/problems/sum-of-beauty-of-all-substrings/", "tryItLabel": "Try on LeetCode"},
]

problems.extend(new_problems)

with open("data.js", "w", encoding="utf-8") as f:
    f.write("const PROBLEMS = ")
    json.dump(problems, f, indent=2)
    f.write(";\n")

# Verification
print(f"Previous grand total: {old_total}")
print(f"New problems added: {len(new_problems)}")
print(f"New grand total: {len(problems)}\n")

topics = {}
for p in new_problems:
    topics[p['topic']] = topics.get(p['topic'], 0) + 1

print("New topic counts:")
print(f"  Trees: {topics.get('Trees', 0)}")
print(f"  Dynamic Programming: {topics.get('Dynamic Programming', 0)}")
print(f"  Bit Manipulation: {topics.get('Bit Manipulation', 0)}")
print(f"  Math: {topics.get('Math', 0)}\n")

print("Additions to existing topics:")
print(f"  Arrays: +{topics.get('Arrays', 0)}")
print(f"  Strings: +{topics.get('Strings', 0)}\n")

print("Duplicates added (intentional, unique IDs):")
print("  LC 54 Spiral Matrix — new_054b")
print("  LC 73 Set Matrix Zeroes — new_073b")
print("  LC 171 Excel Sheet Column Number — new_171b\n")

print("Spot-check 3 new problem IDs + titles:")
print(f"  new_094: {[p['title'] for p in problems if p['id'] == 'new_094'][0]} ✓")
print(f"  new_202: {[p['title'] for p in problems if p['id'] == 'new_202'][0]} ✓")
print(f"  new_2149: {[p['title'] for p in problems if p['id'] == 'new_2149'][0]} ✓")
