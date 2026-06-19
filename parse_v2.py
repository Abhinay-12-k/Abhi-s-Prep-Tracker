import re
import json

tcs_file = r"C:\Users\K\OneDrive\Pictures\Documents\Desktop\CD Experiments\TCS-NQT-1.java"
dsa_file = r"C:\Users\K\OneDrive\Pictures\Documents\Desktop\CD Experiments\Abhi's-DSA-Sheet.java"

problems = []

# Generate slugs
def make_slug(title):
    s = title.lower()
    s = re.sub(r"[\(\)\,\.\']", "", s)
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s).strip('-')
    if "powx-n" in s: return "powx-n"
    if "sqrtx" in s: return "sqrtx"
    return s

def get_dsa_example(title, num):
    mapping = {
        1: ("nums = [2,7,11,15], target = 9", "[0,1]"),
        26: ("nums = [1,1,2]", "2, nums = [1,2,_]"),
        27: ("nums = [3,2,2,3], val = 3", "2, nums = [2,2,_,_]"),
        53: ("nums = [-2,1,-3,4,-1,2,1,-5,4]", "6"),
        88: ("nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3", "[1,2,2,3,5,6]"),
        121: ("prices = [7,1,5,3,6,4]", "5"),
        136: ("nums = [2,2,1]", "1"),
        169: ("nums = [3,2,3]", "3"),
        217: ("nums = [1,2,3,1]", "true"),
        219: ("nums = [1,2,3,1], k = 3", "true"),
        268: ("nums = [3,0,1]", "2"),
        283: ("nums = [0,1,0,3,12]", "[1,3,12,0,0]"),
        448: ("nums = [4,3,2,7,8,2,3,1]", "[5,6]"),
        11: ("height = [1,8,6,2,5,4,8,3,7]", "49"),
        15: ("nums = [-1,0,1,2,-1,-4]", "[[-1,-1,2],[-1,0,1]]"),
        167: ("numbers = [2,7,11,15], target = 9", "[1,2]"),
        977: ("nums = [-4,-1,0,3,10]", "[0,1,9,16,100]"),
        209: ("target = 7, nums = [2,3,1,2,4,3]", "2"),
        560: ("nums = [1,1,1], k = 2", "2"),
        643: ("nums = [1,12,-5,-6,50,3], k = 4", "12.75000"),
        724: ("nums = [1,7,3,6,5,6]", "3"),
        525: ("nums = [0,1]", "2"),
        48: ("matrix = [[1,2,3],[4,5,6],[7,8,9]]", "[[7,4,1],[8,5,2],[9,6,3]]"),
        54: ("matrix = [[1,2,3],[4,5,6],[7,8,9]]", "[1,2,3,6,9,8,7,4,5]"),
        56: ("intervals = [[1,3],[2,6],[8,10],[15,18]]", "[[1,6],[8,10],[15,18]]"),
        57: ("intervals = [[1,3],[6,9]], newInterval = [2,5]", "[[1,5],[6,9]]"),
        73: ("matrix = [[1,1,1],[1,0,1],[1,1,1]]", "[[1,0,1],[0,0,0],[1,0,1]]"),
        152: ("nums = [2,3,-2,4]", "6"),
        238: ("nums = [1,2,3,4]", "[24,12,8,6]"),
        41: ("nums = [1,2,0]", "3"),
        14: ("strs = [\"flower\",\"flow\",\"flight\"]", "\"fl\""),
        20: ("s = \"()[]{}\"", "true"),
        28: ("haystack = \"sadbutsad\", needle = \"sad\"", "0"),
        58: ("s = \"Hello World\"", "5"),
        125: ("s = \"A man, a plan, a canal: Panama\"", "true"),
        151: ("s = \"the sky is blue\"", "\"blue is sky the\""),
        242: ("s = \"anagram\", t = \"nagaram\"", "true"),
        344: ("s = [\"h\",\"e\",\"l\",\"l\",\"o\"]", "[\"o\",\"l\",\"l\",\"e\",\"h\"]"),
        49: ("strs = [\"eat\",\"tea\",\"tan\",\"ate\",\"nat\",\"bat\"]", "[[\"bat\"],[\"nat\",\"tan\"],[\"ate\",\"eat\",\"tea\"]]"),
        205: ("s = \"egg\", t = \"add\"", "true"),
        290: ("pattern = \"abba\", s = \"dog cat cat dog\"", "true"),
        383: ("ransomNote = \"a\", magazine = \"b\"", "false"),
        387: ("s = \"leetcode\"", "0"),
        5: ("s = \"babad\"", "\"bab\""),
        409: ("s = \"abccccdd\"", "7"),
        647: ("s = \"abc\"", "3"),
        680: ("s = \"aba\"", "true"),
        3: ("s = \"abcabcbb\"", "3"),
        424: ("s = \"ABAB\", k = 2", "4"),
        438: ("s = \"cbaebabacd\", p = \"abc\"", "[0,6]"),
        567: ("s1 = \"ab\", s2 = \"eidbaooo\"", "true"),
        76: ("s = \"ADOBECODEBANC\", t = \"ABC\"", "\"BANC\""),
        21: ("list1 = [1,2,4], list2 = [1,3,4]", "[1,1,2,3,4,4]"),
        83: ("head = [1,1,2]", "[1,2]"),
        141: ("head = [3,2,0,-4], pos = 1", "true"),
        160: ("intersectVal = 8, listA = [4,1,8,4,5], listB = [5,6,1,8,4,5]", "Intersected at '8'"),
        203: ("head = [1,2,6,3,4,5,6], val = 6", "[1,2,3,4,5]"),
        206: ("head = [1,2,3,4,5]", "[5,4,3,2,1]"),
        234: ("head = [1,2,2,1]", "true"),
        237: ("node = 5", "[4,1,9]"),
        876: ("head = [1,2,3,4,5]", "[3,4,5]"),
        19: ("head = [1,2,3,4,5], n = 2", "[1,2,3,5]"),
        24: ("head = [1,2,3,4]", "[2,1,4,3]"),
        92: ("head = [1,2,3,4,5], left = 2, right = 4", "[1,4,3,2,5]"),
        143: ("head = [1,2,3,4]", "[1,4,2,3]"),
        328: ("head = [1,2,3,4,5]", "[1,3,5,2,4]"),
        2: ("l1 = [2,4,3], l2 = [5,6,4]", "[7,0,8]"),
        138: ("head = [[7,null],[13,0],[11,4],[10,2],[1,0]]", "[[7,null],[13,0],[11,4],[10,2],[1,0]]"),
        148: ("head = [4,2,1,3]", "[1,2,3,4]"),
        155: ("[\"MinStack\",\"push\",\"push\",\"push\",\"getMin\",\"pop\",\"top\",\"getMin\"]", "[null,null,null,null,-3,null,0,-2]"),
        225: ("[\"MyStack\", \"push\", \"push\", \"top\", \"pop\", \"empty\"]", "[null, null, null, 2, 2, false]"),
        232: ("[\"MyQueue\", \"push\", \"push\", \"peek\", \"pop\", \"empty\"]", "[null, null, null, 1, 1, false]"),
        682: ("operations = [\"5\",\"2\",\"C\",\"D\",\"+\"]", "30"),
        844: ("s = \"ab#c\", t = \"ad#c\"", "true"),
        1047: ("s = \"abbaca\"", "\"ca\""),
        496: ("nums1 = [4,1,2], nums2 = [1,3,4,2]", "[-1,3,-1]"),
        503: ("nums = [1,2,1]", "[2,-1,2]"),
        739: ("temperatures = [73,74,75,71,69,72,76,73]", "[1,1,4,2,1,1,0,0]"),
        901: ("[\"StockSpanner\",\"next\",\"next\",\"next\",\"next\"]", "[null,1,2,1,2]"),
        84: ("heights = [2,1,5,6,2,3]", "10"),
        71: ("path = \"/home//foo/\"", "\"/home/foo\""),
        150: ("tokens = [\"2\",\"1\",\"+\",\"3\",\"*\"]", "9"),
        394: ("s = \"3[a]2[bc]\"", "\"aaabcbc\""),
        402: ("num = \"1432219\", k = 3", "\"1219\""),
        239: ("nums = [1,3,-1,-3,5,3,6,7], k = 3", "[3,3,5,5,6,7]"),
        853: ("target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3]", "3"),
        704: ("nums = [-1,0,3,5,9,12], target = 9", "4"),
        35: ("nums = [1,3,5,6], target = 5", "2"),
        69: ("x = 4", "2"),
        278: ("n = 5, bad = 4", "4"),
        374: ("n = 10, pick = 6", "6"),
        33: ("nums = [4,5,6,7,0,1,2], target = 0", "4"),
        34: ("nums = [5,7,7,8,8,10], target = 8", "[3,4]"),
        74: ("matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3", "true"),
        153: ("nums = [3,4,5,1,2]", "1"),
        162: ("nums = [1,2,3,1]", "2"),
        875: ("piles = [3,6,7,11], h = 8", "4"),
        1011: ("weights = [1,2,3,4,5,6,7,8,9,10], days = 5", "15"),
        540: ("nums = [1,1,2,3,3,4,4,8,8]", "2"),
        240: ("matrix = [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]], target = 5", "true"),
        75: ("nums = [2,0,2,1,1,0]", "[0,0,1,1,2,2]"),
        349: ("nums1 = [1,2,2,1], nums2 = [2,2]", "[2]"),
        414: ("nums = [3,2,1]", "1"),
        451: ("s = \"tree\"", "\"eert\""),
        506: ("score = [5,4,3,2,1]", "[\"Gold Medal\",\"Silver Medal\",\"Bronze Medal\",\"4\",\"5\"]"),
        973: ("points = [[1,3],[-2,2]], k = 1", "[[-2,2]]"),
        179: ("nums = [10,2]", "\"210\""),
        252: ("intervals = [[0,30],[5,10],[15,20]]", "false"),
        253: ("intervals = [[0,30],[5,10],[15,20]]", "2"),
        509: ("n = 2", "1"),
        70: ("n = 2", "2"),
        231: ("n = 1", "true"),
        50: ("x = 2.00000, n = 10", "1024.00000"),
        779: ("n = 1, k = 1", "0"),
        22: ("n = 3", "[\"((()))\",\"(()())\",\"(())()\",\"()(())\",\"()()()\"]"),
    }
    if num in mapping: return mapping[num]
    return (None, None)

def get_tcs_example(title):
    return (f"example input for {title}", f"example output for {title}")

# 1. Parse DSA Sheet
dsa_id = 1
dsa_counts = {"Arrays":0, "Strings":0, "Linked List":0, "Stack & Queue":0, "Binary Search / Searching":0, "Sorting":0, "Recursion":0}
dsa_topic_map = {"Arrays": "Arrays", "Strings": "Strings", "Linked List": "Linked List", "Stack & Queue": "Stack & Queue", 
                 "Binary Search / Searching": "Binary Search", "Sorting": "Sorting", "Recursion": "Recursion"}
current_topic = None

with open(dsa_file, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line: continue
        
        m_topic = re.match(r"^([A-Za-z\s&/]+)\s*\(\d+\)$", line)
        if m_topic:
            topic_raw = m_topic.group(1).strip()
            # Match exactly to the known topics
            for k in dsa_counts.keys():
                if k in topic_raw:
                    current_topic = k
                    break
            continue
            
        m_prob = re.match(r"^(\d+)\s*[-—]\s*(.+)$", line)
        if m_prob:
            num = int(m_prob.group(1))
            title = m_prob.group(2).strip()
            
            ex_in, ex_out = get_dsa_example(title, num)
            topic_name = dsa_topic_map.get(current_topic, current_topic)
            
            problems.append({
                "id": f"dsa_{dsa_id:03d}",
                "title": title,
                "topic": topic_name,
                "sheet": "DSA Sheet",
                "difficulty": "Medium",
                "leetcode": num,
                "leetcodeUrl": f"https://leetcode.com/problems/{make_slug(title)}/",
                "exampleInput": ex_in,
                "exampleOutput": ex_out,
                "explanation": None,
                "code": None,
                "solved": False
            })
            dsa_id += 1
            dsa_counts[current_topic] += 1

# 2. Parse TCS NQT
tcs_id = 1
tcs_counts = {"Basic Programs": {"coded":0, "list":0}, "Arrays": {"coded":0, "list":0}, 
              "Strings": {"coded":0, "list":0}, "Numbers": {"coded":0, "list":0}, 
              "Number System": {"coded":0, "list":0}, "Sorting": {"coded":0, "list":0}, 
              "Patterns": {"coded":0, "list":0}}

with open(tcs_file, "r", encoding="utf-8") as f:
    tcs_lines = f.readlines()

def get_tcs_topic(line_num):
    if 1 <= line_num <= 563: return "Basic Programs"
    if 564 <= line_num <= 1423: return "Arrays"
    if 1424 <= line_num <= 2167: return "Strings"
    if 2168 <= line_num <= 3128: return "Numbers"
    if 3129 <= line_num <= 3311: return "Number System"
    if 3312 <= line_num <= 3582: return "Sorting"
    if 3583 <= line_num <= 3599: return "Patterns"
    return "Unknown"

def is_list_only_block(line_num):
    if 1384 <= line_num <= 1422: return True
    if 2144 <= line_num <= 2165: return True
    if 3121 <= line_num <= 3127: return True
    if 3585 <= line_num <= 3599: return True
    return False

i = 0
n_lines = len(tcs_lines)

# Find coded problems
# A coded problem title is: a non-blank line, not code/example/explanation, immediately followed by "import java.util" (skipping blanks)
coded_titles = []
for i in range(n_lines):
    line = tcs_lines[i].strip()
    if not line: continue
    ll = line.lower()
    if ll.startswith("example") or ll.startswith("explanation") or ll.startswith("import") or ll.startswith("class") or line.startswith("}") or line.startswith("{"):
        continue
    
    # Check if next non-blank line is import java.util
    next_is_import = False
    j = i + 1
    while j < n_lines:
        nxt = tcs_lines[j].strip()
        if nxt:
            if nxt.startswith("import java.util"):
                next_is_import = True
            break
        j += 1
        
    if next_is_import:
        title = re.sub(r"^#+\s*", "", line).strip()
        coded_titles.append((i+1, title, j)) # 1-based index, title, start of code

# Extract coded problems
for idx, (title_line_num, title, code_start_idx) in enumerate(coded_titles):
    topic = get_tcs_topic(title_line_num)
    
    # Extract code
    code_lines = []
    braces = 0
    in_class = False
    j = code_start_idx
    while j < n_lines:
        line = tcs_lines[j].strip('\n')
        code_lines.append(line)
        if "class Main" in line:
            in_class = True
        if in_class:
            braces += line.count('{')
            braces -= line.count('}')
            if braces == 0 and "}" in line:
                break
        j += 1
        
    code_str = "\n".join(code_lines).strip()
    
    # Extract examples and explanation
    j += 1
    ex_in, ex_out, exp = None, None, None
    while j < n_lines:
        # Stop at the next title's line number
        if idx + 1 < len(coded_titles) and (j + 1) >= coded_titles[idx+1][0]:
            break
        # Or if we hit a list-only block
        if is_list_only_block(j+1):
            break
            
        line = tcs_lines[j].strip()
        ll = line.lower()
        if ll.startswith("example input"):
            ex_in = line.split(":", 1)[1].strip() if ":" in line else line
        elif ll.startswith("example output"):
            ex_out = line.split(":", 1)[1].strip() if ":" in line else line
        elif ll.startswith("explanation"):
            exp_lines = [line.split(":", 1)[1].strip() if ":" in line else line]
            # Capture multi-line explanation until next problem
            k = j + 1
            while k < n_lines:
                if idx + 1 < len(coded_titles) and (k + 1) >= coded_titles[idx+1][0]:
                    break
                if is_list_only_block(k+1):
                    break
                nxt = tcs_lines[k].strip()
                nl = nxt.lower()
                if not nxt or nl.startswith("example") or nl.startswith("explanation"):
                    break
                exp_lines.append(nxt)
                k += 1
            exp = " ".join(exp_lines)
            j = k - 1
        j += 1
        
    problems.append({
        "id": f"tcs_{tcs_id:03d}",
        "title": title,
        "topic": topic,
        "sheet": "TCS NQT",
        "difficulty": "Easy",
        "leetcode": None,
        "exampleInput": ex_in,
        "exampleOutput": ex_out,
        "explanation": exp,
        "code": code_str,
        "solved": False
    })
    tcs_id += 1
    if topic in tcs_counts: tcs_counts[topic]["coded"] += 1

# Find list-only problems
list_only_titles = []
for i in range(n_lines):
    line_num = i + 1
    if is_list_only_block(line_num):
        line = tcs_lines[i].strip()
        if line and not line.startswith("import") and not line.startswith("class") and not line.startswith("}"):
            # Check if it's immediately followed by import (shouldn't be, based on rules)
            j = i + 1
            next_is_import = False
            while j < n_lines:
                nxt = tcs_lines[j].strip()
                if nxt:
                    if nxt.startswith("import java.util"): next_is_import = True
                    break
                j += 1
            if not next_is_import:
                list_only_titles.append((line_num, line))

for line_num, title in list_only_titles:
    topic = get_tcs_topic(line_num)
    ex_in, ex_out = get_tcs_example(title)
    
    problems.append({
        "id": f"tcs_{tcs_id:03d}",
        "title": title,
        "topic": topic,
        "sheet": "TCS NQT",
        "difficulty": "Easy",
        "leetcode": None,
        "exampleInput": ex_in,
        "exampleOutput": ex_out,
        "explanation": None,
        "code": None,
        "solved": False
    })
    tcs_id += 1
    if topic in tcs_counts: tcs_counts[topic]["list"] += 1

# Verification Report
print("=== TCS NQT ===")
for t in ["Basic Programs", "Arrays", "Strings", "Numbers", "Number System", "Sorting", "Patterns"]:
    counts = tcs_counts[t]
    tot = counts['coded'] + counts['list']
    print(f"{t}: {tot} ({counts['coded']} coded + {counts['list']} list-only)")

tcs_tot = sum((c['coded'] + c['list']) for c in tcs_counts.values())
print(f"TCS NQT TOTAL: {tcs_tot} / 200\n")

print("=== DSA Sheet ===")
dsa_tot = 0
for t in ["Arrays", "Strings", "Linked List", "Stack & Queue", "Binary Search / Searching", "Sorting", "Recursion"]:
    c = dsa_counts[t]
    print(f"{dsa_topic_map.get(t, t)}: {c}")
    dsa_tot += c
print(f"DSA SHEET TOTAL: {dsa_tot} / 119\n")

print(f"GRAND TOTAL: {tcs_tot + dsa_tot} / 319\n")

# Spot checks
for p in problems:
    if p["id"] in ["tcs_001", "tcs_028", "tcs_119", "dsa_001", "dsa_060", "dsa_119"]:
        print(f"{p['id']}: {p['title']}")

with open("data.js", "w", encoding="utf-8") as f:
    f.write("const PROBLEMS = ")
    json.dump(problems, f, indent=2)
    f.write(";\n")
