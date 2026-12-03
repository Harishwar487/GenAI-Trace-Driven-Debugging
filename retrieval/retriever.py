
import json
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

POLICY_DIR = BASE_DIR / "data" / "policies"

DB_DIR = BASE_DIR / "chroma_db"


# ==========================================
# 2. LOAD EMBEDDING MODEL
# ==========================================

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")


# ==========================================
# 3. CONNECT TO CHROMADB
# ==========================================

client = chromadb.PersistentClient(
    path=str(DB_DIR)
)

collection = client.get_or_create_collection(
    name="company_policies"
)


# ==========================================
# 4. LOAD POLICY DOCUMENTS
# ==========================================

def load_policy_documents():

    documents = []
    ids = []
    metadatas = []

    for file_path in POLICY_DIR.glob("*.json"):

        with open(file_path, "r", encoding="utf-8") as file:
            policy = json.load(file)

        policy_name = policy["policy_name"]

        # Handle policies with multiple versions
        if "versions" in policy:

            for version in policy["versions"]:

                text = (
                    f"{policy_name}. "
                    f"Version: {version['version']}. "
                    f"Status: {version['status']}. "
                    f"{version['description']}"
                )

                documents.append(text)

                ids.append(
                    f"{file_path.stem}_v{version['version']}"
                )

                metadatas.append({
                    "policy_type": policy["policy_type"],
                    "version": version["version"],
                    "status": version["status"],
                    "source": file_path.name
                })

        else:

            text = (
                f"{policy_name}. "
                f"{policy['description']}"
            )

            documents.append(text)

            ids.append(file_path.stem)

            metadatas.append({
                "policy_type": policy["policy_type"],
                "version": policy["version"],
                "status": policy["status"],
                "source": file_path.name
            })

    return documents, ids, metadatas


# ==========================================
# 5. BUILD VECTOR DATABASE
# ==========================================

def build_vector_database():

    documents, ids, metadatas = load_policy_documents()

    # Convert documents into embeddings
    embeddings = model.encode(documents).tolist()

    # Store or update documents in ChromaDB
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("\n================================")
    print("VECTOR DATABASE CREATED")
    print("================================")

    print("Total documents:", collection.count())


# ==========================================
# 6. SEARCH POLICY DOCUMENTS
# ==========================================

def search_policy(question, number_of_results=2):

    # Convert user's question into an embedding
    question_embedding = model.encode(question).tolist()

    # Get total document count
    total_count = collection.count()

    if total_count == 0:

        print("No policy documents found.")

        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    # Search only current policies
    results = collection.query(

        query_embeddings=[question_embedding],

        # Exclude outdated policies
        where={
            "status": "current"
        },

        n_results=min(
            number_of_results,
            total_count
        ),

        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    print("\n================================")
    print("SEMANTIC SEARCH RESULTS")
    print("================================")

    print("Question:", question)

    if not results["documents"] or not results["documents"][0]:

        print("No matching policies found.")

        return results

    for i, document in enumerate(results["documents"][0]):

        metadata = results["metadatas"][0][i]

        distance = results["distances"][0][i]

        print(f"\nResult {i + 1}")

        print("Document:", document)

        print("Policy type:", metadata["policy_type"])

        print("Version:", metadata["version"])

        print("Status:", metadata["status"])

        print("Source:", metadata["source"])

        print("Distance:", distance)

    return results


# ==========================================
# 7. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    # Create or update vector database
    build_vector_database()

    # Test questions
    test_questions = [

        "Can I get my money back for a laptop?",

        "How long is the laptop warranty?",

        "How many annual leaves can employees take?"

    ]

    # Search each question
    for question in test_questions:

        search_policy(
            question,
            number_of_results=2
        )
