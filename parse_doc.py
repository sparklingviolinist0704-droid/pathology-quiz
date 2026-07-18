import re
import json

# Read the raw text
with open('raw_text.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Normalize: replace various whitespace
text = text.replace('\r\n', '\n').replace('\r', '\n')

# Split into choice questions and essay questions
# Find the marker "问答题"
essay_marker = text.find('问答题')
if essay_marker > 0:
    choice_text = text[:essay_marker]
    essay_text = text[essay_marker:]
else:
    choice_text = text
    essay_text = ''

# Find case analysis marker
case_marker = essay_text.find('病例分析')
if case_marker > 0:
    essay_text = essay_text[:case_marker]

print(f"Choice text length: {len(choice_text)}")
print(f"Essay text length: {len(essay_text)}")

# ── Parse Multiple Choice Questions ──
# Pattern: number. question text (maybe across lines) Options A-E 【答案】X
# We'll split by the question number pattern

# First, let's find all question start positions
# A question starts with a number followed by either "." or "．"
choice_pattern = re.compile(r'(?:^|\n)\s*(\d+)\s*[\.．]\s*')
matches = list(choice_pattern.finditer(choice_text))

questions = []
for i, match in enumerate(matches):
    q_num = int(match.group(1))
    start = match.end()
    # End is the next match start or end of choice_text
    if i + 1 < len(matches):
        end = matches[i + 1].start()
    else:
        end = len(choice_text)

    raw = choice_text[start:end].strip()

    # Find the answer: 【答案】
    ans_match = re.search(r'【答案】\s*([A-E]+)', raw)
    if not ans_match:
        continue

    answer = ans_match.group(1).strip()
    q_body = raw[:ans_match.start()].strip()

    # Extract options: A． or A. or A、 patterns
    # Options can span multiple lines
    options = []
    # Match option letters followed by content
    opt_pattern = re.compile(r'([A-E])\s*[．.、]\s*(.+?)(?=\s*[A-E]\s*[．.、]|\Z)', re.DOTALL)
    opt_matches = list(opt_pattern.finditer(q_body))

    for om in opt_matches:
        label = om.group(1)
        content = om.group(2).strip()
        # Clean up whitespace within option content
        content = re.sub(r'\s+', ' ', content)
        options.append({"label": label, "text": content})

    # The question stem is everything before the first option
    if opt_matches:
        stem_end = opt_matches[0].start()
        stem = q_body[:stem_end].strip()
    else:
        stem = q_body

    # Clean up stem
    stem = re.sub(r'\s+', ' ', stem).strip()

    if stem and options and answer:
        questions.append({
            "id": q_num,
            "type": "choice",
            "question": stem,
            "options": options,
            "answer": answer
        })

print(f"Parsed {len(questions)} multiple choice questions")

# ── Parse Essay Questions ──
essay_questions = []
# Pattern for essay questions
essay_pattern = re.compile(r'(?:^|\n)\s*(\d+)\s*[\.．、]\s*')
essay_matches = list(essay_pattern.finditer(essay_text))

for i, match in enumerate(essay_matches):
    q_num = int(match.group(1))
    start = match.end()
    if i + 1 < len(essay_matches):
        end = essay_matches[i + 1].start()
    else:
        end = len(essay_text)

    raw = essay_text[start:end].strip()

    # Find answer: 【答案】
    ans_match = re.search(r'【答案】\s*', raw)
    if not ans_match:
        continue

    stem = raw[:ans_match.start()].strip()
    answer_text = raw[ans_match.end():].strip()

    # Clean up
    stem = re.sub(r'\s+', ' ', stem)
    answer_text = re.sub(r'\s+', ' ', answer_text)

    if stem:
        essay_questions.append({
            "id": 1000 + q_num,  # offset to avoid collision
            "type": "essay",
            "question": stem,
            "answer": answer_text
        })

print(f"Parsed {len(essay_questions)} essay questions")

# ── Output as JS ──
all_q = questions + essay_questions

js_lines = ['const QUESTION_BANK = [']
for q in all_q:
    js_lines.append('  {')
    js_lines.append(f'    "id": {q["id"]},')
    js_lines.append(f'    "type": "{q["type"]}",')
    js_lines.append(f'    "question": {json.dumps(q["question"], ensure_ascii=False)},')
    if q["type"] == "choice":
        js_lines.append(f'    "options": {json.dumps(q["options"], ensure_ascii=False)},')
        js_lines.append(f'    "answer": "{q["answer"]}",')
        js_lines.append(f'    "session": "题库"')
    else:
        js_lines.append(f'    "answer": {json.dumps(q["answer"], ensure_ascii=False)},')
        js_lines.append(f'    "session": "问答题"')
    js_lines.append('  },')
js_lines.append('];')

with open('questions_bank.js', 'w', encoding='utf-8') as f:
    f.write('\n'.join(js_lines))

print(f"Written {len(all_q)} total questions to questions_bank.js")
print("\nSample choice question:")
if questions:
    print(json.dumps(questions[0], ensure_ascii=False, indent=2))
print("\nSample essay question:")
if essay_questions:
    print(json.dumps(essay_questions[0], ensure_ascii=False, indent=2))
