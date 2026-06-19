import re
import json

tcs_file = r"C:\Users\K\OneDrive\Pictures\Documents\Desktop\CD Experiments\TCS-NQT-1.java"
dsa_file = r"C:\Users\K\OneDrive\Pictures\Documents\Desktop\CD Experiments\Abhi's-DSA-Sheet.java"

problems = []
tcs_id = 1
dsa_id = 1

def make_slug(title):
    s = title.lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    # Handle specific irregular slugs if any
    if "powx-n" in s: return "powx-n"
    if "sqrtx" in s: return "sqrtx"
    return s

def get_dsa_example(title):
    mapping = {
        "Two Sum": ("nums = [2,7,11,15], target = 9", "[0,1]"),
        "Remove Duplicates from Sorted Array": ("nums = [1,1,2]", "2, nums = [1,2,_]"),
        "Remove Element": ("nums = [3,2,2,3], val = 3", "2, nums = [2,2,_,_]"),
        "Maximum Subarray": ("nums = [-2,1,-3,4,-1,2,1,-5,4]", "6"),
        "Merge Sorted Array": ("nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3", "[1,2,2,3,5,6]"),
        "Best Time to Buy and Sell Stock": ("prices = [7,1,5,3,6,4]", "5"),
        "Single Number": ("nums = [2,2,1]", "1"),
        "Valid Parentheses": ("s = \"()[]{}\"", "true"),
        "Reverse String": ("s = [\"h\",\"e\",\"l\",\"l\",\"o\"]", "[\"o\",\"l\",\"l\",\"e\",\"h\"]"),
        "Binary Search": ("nums = [-1,0,3,5,9,12], target = 9", "4"),
        "Fibonacci Number": ("n = 2", "1"),
        "Climbing Stairs": ("n = 2", "2"),
    }
    if title in mapping:
        return mapping[title]
    return (f"Example input for {title}", f"Example output for {title}")

# 1. Parse DSA Sheet
current_topic = "Unknown"
with open(dsa_file, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line: continue
        
        m_topic = re.match(r"^([A-Za-z\s&]+)\s*\(\d+\)$", line)
        if m_topic:
            current_topic = m_topic.group(1).strip()
            continue
            
        if not re.search(r"\d", line):
            continue
            
        m_prob = re.match(r"^(\d+)\s*[-—]\s*(.+)$", line)
        if m_prob:
            num = int(m_prob.group(1))
            title = m_prob.group(2).strip()
            title = re.sub(r"\(.*?\)", "", title).strip()
            
            ex_in, ex_out = get_dsa_example(title)
            
            problems.append({
                "id": f"dsa_{dsa_id:03d}",
                "title": title,
                "topic": current_topic,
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

# 2. Parse TCS NQT
with open(tcs_file, "r", encoding="utf-8") as f:
    tcs_content = f.read()

tcs_lines = tcs_content.split('\n')

current_topic = "Basic Programs"
state = "SEARCHING_TITLE"
title = ""
code_lines = []
example_input = ""
example_output = ""
explanation = ""

def save_tcs_problem():
    global tcs_id, title, code_lines, example_input, example_output, explanation
    if not title: return
    
    title = title.strip()
    title = re.sub(r"^###\s*", "", title)
    title = re.sub(r"^#\s*", "", title)
    
    code_str = "\n".join(code_lines).strip() if code_lines else None
    
    if not example_input and not code_str:
        ex_in = f"Example input for {title}"
        ex_out = f"Example output for {title}"
    else:
        ex_in = example_input.strip() or None
        ex_out = example_output.strip() or None
        
    problems.append({
        "id": f"tcs_{tcs_id:03d}",
        "title": title,
        "topic": current_topic,
        "sheet": "TCS NQT",
        "difficulty": "Easy",
        "leetcode": None,
        "exampleInput": ex_in,
        "exampleOutput": ex_out,
        "explanation": explanation.strip() or None,
        "code": code_str,
        "solved": False
    })
    tcs_id += 1
    
    title = ""
    code_lines = []
    example_input = ""
    example_output = ""
    explanation = ""

i = 0
while i < len(tcs_lines):
    line = tcs_lines[i].strip()
    l_lower = line.lower()
    
    if not line:
        i += 1
        continue
        
    if "basic programs" in l_lower and len(line) < 30: current_topic = "Basic Programs"; i+=1; continue
    if "problems on arrays" in l_lower or "problems on array" in l_lower: current_topic = "Arrays"; i+=1; continue
    if "problems on string" in l_lower: current_topic = "Strings"; i+=1; continue
    if "problems on numbers" in l_lower and "system" not in l_lower: current_topic = "Numbers"; i+=1; continue
    if "problems on number system" in l_lower: current_topic = "Number Conversions"; i+=1; continue
    if "problems on sorting" in l_lower: current_topic = "Sorting"; i+=1; continue
    if "patterns" == l_lower: current_topic = "Patterns"; i+=1; continue
    
    if state == "SEARCHING_TITLE":
        if "example input" in l_lower or "example output" in l_lower:
            i += 1
            continue
        
        if line.startswith("import java.util") or line.startswith("class Main"):
            state = "IN_CODE"
            code_lines.append(line)
        else:
            has_code_or_example_soon = False
            for j in range(i+1, min(i+10, len(tcs_lines))):
                nxt = tcs_lines[j].strip().lower()
                if "import java.util" in nxt or "class main" in nxt or "example input" in nxt:
                    has_code_or_example_soon = True
                    break
            
            if has_code_or_example_soon:
                title = line
                state = "WAITING_FOR_CONTENT"
            else:
                if len(line) > 10 and not line.startswith("example") and not line.startswith("explanation") and not "\\" in line:
                    title = line
                    save_tcs_problem()
                    
    elif state == "WAITING_FOR_CONTENT":
        if line.startswith("import java.util") or line.startswith("class Main"):
            state = "IN_CODE"
            code_lines.append(line)
        elif l_lower.startswith("example input"):
            example_input = line.split(":", 1)[1] if ":" in line else line
            state = "IN_EXAMPLES"
        elif l_lower.startswith("example output"):
            example_output = line.split(":", 1)[1] if ":" in line else line
            state = "IN_EXAMPLES"
            
    elif state == "IN_CODE":
        if l_lower.startswith("example input"):
            example_input = line.split(":", 1)[1] if ":" in line else line
            state = "IN_EXAMPLES"
        elif l_lower.startswith("example output"):
            example_output = line.split(":", 1)[1] if ":" in line else line
            state = "IN_EXAMPLES"
        else:
            code_lines.append(line)
            if line == "}":
                nxt = tcs_lines[i+1].strip() if i+1 < len(tcs_lines) else ""
                nxt_lower = nxt.lower()
                if nxt and not nxt_lower.startswith("example") and not nxt_lower.startswith("explanation") and not nxt.startswith("}"):
                    # we might be at the end of the code
                    # Let's just wait and see if next lines are examples. If not, it will be handled.
                    pass
                    
    elif state == "IN_EXAMPLES":
        if l_lower.startswith("example output"):
            example_output = line.split(":", 1)[1] if ":" in line else line
        elif l_lower.startswith("explanation"):
            explanation = line.split(":", 1)[1] if ":" in line else line
        else:
            save_tcs_problem()
            title = line
            state = "WAITING_FOR_CONTENT"
            # It might just be another title with no code soon
            has_code_or_example_soon = False
            for j in range(i+1, min(i+10, len(tcs_lines))):
                nxt = tcs_lines[j].strip().lower()
                if "import java.util" in nxt or "class main" in nxt or "example input" in nxt:
                    has_code_or_example_soon = True
                    break
            if not has_code_or_example_soon:
                 if len(line) > 10 and not line.startswith("example") and not line.startswith("explanation") and not "\\" in line:
                    save_tcs_problem()
                    state = "SEARCHING_TITLE"
                
    i += 1

save_tcs_problem()

with open("data.js", "w", encoding="utf-8") as f:
    f.write("const PROBLEMS = ")
    json.dump(problems, f, indent=2)
    f.write(";\n")

print(f"Parsed {tcs_id-1} TCS problems and {dsa_id-1} DSA problems. Total: {len(problems)}")
