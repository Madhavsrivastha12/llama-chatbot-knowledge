# Simple RAG pipeline demo

def retrieve_context(query):
    return "Retrieved context from Qdrant"

def generate_response(query, context):
    return f"Answer based on: {context}"

if __name__ == "__main__":
    query = input("Enter query: ")
    context = retrieve_context(query)
    response = generate_response(query, context)
    print(response)
