"""sentences = [
"Employees receive 20 annual leave days",
"Employees receive 10 sick leave days",
"Working hours are 9 AM to 6 PM",
"Manager approval is required for leave"
]
keyword = input("Enter a keyword: ").strip().lower()
for sentence in sentences:
    if keyword in sentence.lower():
        print(sentence) """

#--------------------------------#

import pymupdf
import re

# Step 1: PDF location
pdf_path = "documents/employee_handbook.pdf"

# Step 2: Open PDF
document = pymupdf.open(pdf_path)

# Step 3: Accept user question
question = input("Ask your question: ").strip().lower()

# Step 4: Remove common question words
stop_words = {
    "what", "when", "where", "which",
    "how", "many", "much", "do",
    "does", "is", "are", "the",
    "a", "an", "of", "to"
}

# Step 5: Extract important keywords
words = re.findall(r"\b\w+\b", question)
keywords = [word for word in words if word not in stop_words]

# Step 6: Search PDF
matches = []
for page_number, page in enumerate(document, start=1):
    text = page.get_text()
    # Split page text into lines
    lines = text.split("\n")
    
    for line in lines:
        line_words = re.findall(r"\b\w+\b", line.lower())
        score = 0
        
        for keyword in keywords:
            if keyword in line_words:
                score += 1
                
        if score > 0:
            matches.append((score, page_number, line))

# Step 7: Close PDF
document.close()

# Step 8: Sort matches by relevance
matches.sort(reverse=True)

# Step 9: Display results
if matches:
    print("\nRelevant Information:\n")
    for score, page_number, line in matches[:5]:
        print("Answer:", line)
        print("Source:", pdf_path)
        print("Page:", page_number)
        print("Match Score:", score)
        print()
else:
    print("No matching information found.")