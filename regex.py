import re

text = "Ravi scored 90 marks in Python. Ravi scored 85 in Java."

result = re.match("Ravi", text)
print("Match:", result.group())

result = re.search("Python", text)
print("Search:", result.group())

result = re.fullmatch(r"\d{10}", "9876543210")
print("Full Match:", bool(result))

result = re.findall(r"\d+", text)
print("Find All:", result)

result = re.finditer("Ravi", text)

for match in result:
    print("Find Iter:", match.group(), match.start())

result = re.sub("Ravi", "Priya", text)
print("Substitution:", result)

result = re.split(r"\s+", text)
print("Split:", result)

pattern = re.compile(r"\d+")
print("Compiled:", pattern.findall(text))

print("Letters:", re.findall(r"[A-Za-z]+", text))
print("Digits:", re.findall(r"[0-9]+", text))

print("Two Digits:", re.findall(r"\d{2}", text))
print("One or More:", re.findall(r"\d+", text))

result = re.search(r"(\w+) scored (\d+)", text)

print("Name:", result.group(1))
print("Marks:", result.group(2))

print("Starts with Ravi:", bool(re.search(r"^Ravi", text)))
print("Ends with Java:", bool(re.search(r"Java\.$", text)))

result = re.search("python", text, re.IGNORECASE)
print("Ignore Case:", result.group())

email = "student@gmail.com"

pattern = r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$"

if re.fullmatch(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")
