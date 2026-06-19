import json

with open("data.js", "r", encoding="utf-8") as f:
    content = f.read()

json_str = content.replace("const PROBLEMS = ", "").strip()
if json_str.endswith(";"):
    json_str = json_str[:-1]

problems = json.loads(json_str)

def get_example(title):
    t = title.lower()
    # Arrays
    if "same or not" in t: return "arr1 = [1, 2, 3], arr2 = [3, 2, 1]", "Same"
    if "array type" in t: return "arr = [2, 4, 6]", "Even"
    if "missing elements" in t: return "arr = [1, 3, 5], range = [1, 5]", "2, 4"
    if "triplets with a given sum" in t: return "arr = [1, 2, 3, 4, 5], sum = 9", "[2, 3, 4]"
    if "even and odd elements" in t: return "arr = [1, 2, 3, 4]", "Even: 2, Odd: 2"
    if "basic array operations" in t: return "arr = [1, 2], insert(3)", "[1, 2, 3]"
    if "smallest and largest" in t: return "arr = [5, 1, 9, 3]", "Smallest: 1, Largest: 9"
    if "sum of elements" in t: return "arr = [1, 2, 3]", "6"
    if "longest palindrome in an array" in t: return "arr = [121, 123, 1221]", "1221"
    if "remove duplicate elements" in t: return "arr = [1, 2, 2, 3]", "[1, 2, 3]"
    if "minimum scalar product" in t: return "v1 = [1, 2, 3], v2 = [4, 5, 6]", "1*6 + 2*5 + 3*4 = 28"
    if "sum of positive square elements" in t: return "arr = [1, 4, 9, 2]", "14 (1 + 4 + 9)"
    if "second smallest element" in t: return "arr = [5, 2, 8, 1]", "2"
    if "sorting the elements" in t: return "arr = [3, 1, 2]", "[1, 2, 3]"
    if "reversing an array" in t: return "arr = [1, 2, 3]", "[3, 2, 1]"
    if "disjoint or not" in t: return "arr1 = [1, 2], arr2 = [3, 4]", "Disjoint"
    if "maximum scalar product" in t: return "v1 = [1, 2, 3], v2 = [4, 5, 6]", "3*6 + 2*5 + 1*4 = 32"
    if "made equal" in t: return "arr = [50, 75, 100]", "Yes"
    if "distinct elements" in t: return "arr = [1, 2, 2, 3]", "3"
    if "largest number" in t: return "arr = [1, 5, 3]", "5"
    if "second smallest and second largest" in t: return "arr = [1, 2, 3, 4]", "Second Smallest: 2, Second Largest: 3"
    if "rotate array by k" in t: return "arr = [1, 2, 3, 4], K = 2", "[3, 4, 1, 2]"
    if "symmetric pairs" in t: return "arr = [[1, 2], [3, 4], [2, 1]]", "[1, 2]"
    if "maximum product subarray" in t: return "arr = [2, 3, -2, 4]", "6"
    if "majority element" in t: return "arr = [3, 3, 4, 2, 4, 4, 2, 4, 4]", "4"
    if "leaders in an array" in t: return "arr = [16, 17, 4, 3, 5, 2]", "[17, 5, 2]"
    if "longest consecutive sequence" in t: return "arr = [100, 4, 200, 1, 3, 2]", "4 (sequence: 1, 2, 3, 4)"
    if "alternate positive and negative" in t: return "arr = [1, 2, -3, -4]", "[1, -3, 2, -4]"
    if "product of array except self" in t: return "arr = [1, 2, 3, 4]", "[24, 12, 8, 6]"
    if "merge two sorted arrays" in t: return "arr1 = [1, 3], arr2 = [2, 4]", "[1, 2, 3, 4]"
    if "pairs with a given sum" in t: return "arr = [1, 5, 7, -1, 5], sum = 6", "(1, 5), (7, -1)"
    if "minimum number of jumps" in t: return "arr = [1, 3, 5, 8, 9, 2, 6, 7, 6, 8, 9]", "3"
    if "subset of another array" in t: return "arr1 = [11, 1, 13, 21, 3, 7], arr2 = [11, 3, 7, 1]", "Yes"
    if "second smallest number" in t: return "arr = [12, 13, 1, 10, 34, 1]", "10"
    if "replace each element by its rank" in t: return "arr = [20, 15, 26, 2, 98, 6]", "[4, 3, 5, 1, 6, 2]"
    if "circular rotation" in t: return "arr = [1, 2, 3, 4, 5], steps = 2", "[4, 5, 1, 2, 3]"

    # Strings
    if "copy a string" in t: return "str = \"hello\"", "hello"
    if "print a string" in t: return "str = \"TCS\"", "TCS"
    if "print the length of a string" in t: return "str = \"hello\"", "5"
    if "compare two strings" in t: return "str1 = \"hello\", str2 = \"hello\"", "Equal"
    if "length without using strlen" in t: return "str = \"TCS\"", "3"
    if "toggle each character" in t: return "str = \"HeLlO\"", "hElLo"
    if "remove spaces from a string" in t: return "str = \"h e l l o\"", "hello"
    if "replace substring" in t: return "str = \"hello world\", old = \"world\", new = \"there\"", "hello there"
    if "highest number of repeated letters" in t: return "str = \"hello world\"", "l"
    if "without repeating characters" in t: return "str = \"abcabcbb\"", "3"
    if "rotation of another" in t: return "str1 = \"ABCD\", str2 = \"CDAB\"", "Yes"
    if "first non-repeating character" in t: return "str = \"leetcode\"", "l"
    if "preserving order" in t: return "str = \"programming\"", "progamin"
    if "longest palindromic substring" in t: return "str = \"babad\"", "bab"
    if "string compression" in t: return "str = \"aaabbc\"", "a3b2c1"
    if "isomorphic" in t: return "str1 = \"egg\", str2 = \"add\"", "Yes"
    if "longest common prefix" in t: return "strs = [\"flower\", \"flow\", \"flight\"]", "fl"
    if "title case without built-in" in t: return "str = \"hello world\"", "Hello World"
    if "make two strings anagrams" in t: return "str1 = \"tea\", str2 = \"toe\"", "2"
    if "common subsequence" in t: return "str1 = \"abc\", str2 = \"ac\"", "2"
    if "wildcard matching" in t: return "str = \"aa\", pattern = \"*\"", "Yes"

    # Numbers
    if "armstrong numbers between two intervals" in t: return "start = 100, end = 200", "153"
    if "maximum number of handshakes" in t: return "n = 5", "10"
    if "quadrants in which coordinates lie" in t: return "x = -2, y = 3", "Second Quadrant"
    if "days in a given month" in t: return "month = 2, year = 2024", "29"
    if "times digit 3 occurs" in t: return "n = 13", "2"
    if "exactly 9 divisors" in t: return "n = 100", "2"
    if "maximum and minimum digit" in t: return "n = 4729", "Max: 9, Min: 2"

    # Patterns
    if "right triangle star" in t: return "n = 3", "*\\n**\\n***"
    if "right triangle number" in t: return "n = 3", "1\\n12\\n123"
    if "inverted triangle" in t: return "n = 3", "***\\n**\\n*"
    if "pyramid (stars)" in t: return "n = 3", "  *  \\n *** \\n*****"
    if "pyramid (numbers)" in t: return "n = 3", "  1  \\n 123 \\n12345"
    if "inverted pyramid" in t: return "n = 3", "*****\\n *** \\n  *  "
    if "diamond (stars)" in t: return "n = 3", "  *  \\n *** \\n*****\\n *** \\n  *  "
    if "diamond (numbers)" in t: return "n = 3", "  1  \\n 123 \\n12345\\n 123 \\n  1  "
    if "hollow square" in t: return "n = 3", "***\\n* *\\n***"
    if "floyd's triangle" in t: return "n = 3", "1\\n2 3\\n4 5 6"
    if "character triangle" in t: return "n = 3", "A\\nAB\\nABC"
    if "butterfly pattern" in t: return "n = 2", "*  *\\n****\\n****\\n*  *"
    if "palindromic pyramid pattern" in t: return "n = 3", "  1  \\n 212 \\n32123"
    if "solid & hollow rectangle" in t: return "rows = 3, cols = 3", "***\\n* *\\n***"
    if "pascal's triangle" in t: return "n = 3", "  1  \\n 1 1 \\n1 2 1"

    # Fallback
    return "example input for " + title, "example output for " + title

changed_count = 0
changed_samples = []

for p in problems:
    if p["sheet"] == "TCS NQT" and p["code"] is None:
        old_in = p["exampleInput"]
        old_out = p["exampleOutput"]
        
        new_in, new_out = get_example(p["title"])
        
        p["exampleInput"] = new_in
        p["exampleOutput"] = new_out
        
        changed_count += 1
        if changed_count <= 5:
            changed_samples.append({
                "title": p["title"],
                "old_in": old_in,
                "new_in": new_in,
                "old_out": old_out,
                "new_out": new_out
            })

print("Verification Before Finishing\n")
for i, s in enumerate(changed_samples):
    print(f"{i+1}. [{s['title']}]")
    print(f"   OLD IN:  '{s['old_in']}' \n   NEW IN:  '{s['new_in']}'")
    print(f"   OLD OUT: '{s['old_out']}' \n   NEW OUT: '{s['new_out']}'\n")

print(f"Total problems with exampleInput/exampleOutput changed: {changed_count}")

tcs_coded = sum(1 for p in problems if p["sheet"] == "TCS NQT" and p["code"] is not None)
dsa_total = sum(1 for p in problems if p["sheet"] == "DSA Sheet")

print(f"Total TCS NQT problems (coded, unchanged): {tcs_coded}")
print(f"Total DSA Sheet problems (unchanged): {dsa_total}")
print(f"Grand total: {len(problems)}")

with open("data.js", "w", encoding="utf-8") as f:
    f.write("const PROBLEMS = ")
    json.dump(problems, f, indent=2)
    f.write(";\n")
