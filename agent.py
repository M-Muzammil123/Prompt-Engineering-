from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.9,
    top_p=0.9,
    max_output_tokens=1024
)

# Elements of the prompt
instruction = "Answer the user's question politely and provide accurate information. if the information is not available, say sorry."

context = (
    "You are a virtual assistant for Sunshine Hotel. The hotel offers a variety of amenities, "
    "including a swimming pool, free Wi-Fi, a fitness center, and an in-house restaurant."
)
input_data = (
    "Additional Information:\n"
    "- Check-in time: 2:00 PM\n"
    "- Check-out time: 11:00 AM\n"
    "- Address: 123 Beachside Lane, Miami, FL\n"
    "- Contact: +1-800-555-6789"
)
question = input("Enter the the question: ")

# Combine elements into a single prompt
prompt = f"{instruction}\n\n{context}\n\n{input_data}\n\nUser's Question: {question}"

# Invoke the LLM with the constructed prompt
result = llm.invoke(prompt)

# Print the result
print(result)

