from typing import TypedDict, Annotated, Optional, Literal
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)

#Schema
class Review(TypedDict):
    summary :Annotated[str, "A brief summary of review"] 
    sentiment : Annotated[str, "Return Sentiment of review either negative, positive or neutreal"]
    key_themes: Annotated[list[str], "Write down all key thems in the review in a list"]
    pros: Annotated[Optional[list[str]], "Write down all the pros inside a list"]
    cons: Annotated[Optional[list[str]], "Write down all the cons inside a list"]
    name: Annotated[Optional[str], "Write the name of the reviewer"]


structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""I recently upgraded to the Samsung Galaxy S24 Ultra, and    I must say, it’s an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I’m gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.

    The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

    However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung’s One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

    Pros:
    Insanely powerful processor (great for gaming and productivity)
    Stunning 200MP camera with incredible zoom capabilities
    Long battery life with fast charging
    S-Pen support is unique and useful
                                 
    Review by Nitin Patil""")

print(result)
    

#'''{'summary': "Nitin Patil's review of the Samsung Galaxy S24 Ultra highlights its impressive performance and camera capabilities while expressing concerns about weight, bloatware, and price. The phone's Snapdragon 8 Gen 3 processor delivers exceptional speed for gaming and multitasking, the 5000mAh battery provides all-day endurance with fast charging, and the 200MP camera excels in low-light conditions and zoom (up to 100x). The S-Pen integration adds unique utility for note-taking and sketching, though it's underutilized by Nitin. However, the phone's size and weight make one-handed use uncomfortable, Samsung's bloatware (five redundant apps) frustrates him, and the $1,300 price tag feels excessive for non-essential features.", 'sentiment': 'Mixed', 'key_themes': ['Performance (processor, battery, charging)', 'Camera capabilities (200MP, night mode, zoom)', 'S-Pen utility', 'Physical design drawbacks (weight/size)', 'Bloatware criticism', 'Price sensitivity'], 'pros': ['Snapdragon 8 Gen 3 processor for gaming/productivity', '200MP camera with stunning night mode and 100x zoom', '5000mAh battery with 45W fast charging', 'S-Pen support for creative tasks'], 'cons': ['Heavy weight/size hinders one-handed use', 'Excessive bloatware (redundant Samsung apps)', 'High price point ($1,300) for non-essential features'], 'name': 'Nitin Patil'}'''
