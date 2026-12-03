
from sentence_transformers import SentenceTransformer

# Load a pre-trained embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

# Sample sentences
sentences = [
    "Customers can return a laptop within 30 days.",
    "What is the laptop refund period?",
    "Employees receive 24 days of annual leave."
]

# Convert sentences into embeddings
embeddings = model.encode(sentences)

# Display results
print("\n========== EMBEDDING RESULTS ==========")

for sentence, embedding in zip(sentences, embeddings):
    print("\nSentence:", sentence)
    print("Embedding dimensions:", len(embedding))
    print("First 10 numbers:", embedding[:10])

print("\nEmbeddings generated successfully!")
