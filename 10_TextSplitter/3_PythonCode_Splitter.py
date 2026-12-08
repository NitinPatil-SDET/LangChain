from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

# Step 1: Python code stored as a string
text = '''
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade  # Grade is a float, such as 8.5 or 9.2

    def get_details(self):
        return self.name

    def is_passing(self):
        return self.grade >= 6.0


# Example usage
student1 = Student("Aarav", 20, 8.2)

print(student1.get_details())

if student1.is_passing():
    print("The student is passing.")
else:
    print("The student is not passing.")
'''

# Step 2: Initialize a Python language-aware text splitter
splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=200,
    chunk_overlap=0
)

# Step 3: Split the Python code
chunks = splitter.split_text(text)

#print(chunks[1])

# Step 4: Print the total number of chunks
print(f"Total chunks created: {len(chunks)}")

# Step 5: Print every chunk safely
for index, chunk in enumerate(chunks, start=1):
    print("\n" + "=" * 60)
    print(f"Chunk {index}")
    print(f"Chunk length: {len(chunk)} characters")
    print("-" * 60)
    print(chunk)
