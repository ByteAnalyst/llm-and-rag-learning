import chromadb
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection('study_buddy_ai')

collection.add(
    documents=['The capital of France is Paris.',
               'The capital of Germany is Berlin.'
               ],
    ids=['id1', 'id2'],    
)

results = collection.query(
    query_texts=["This is a query document about hawaii"], # Chroma will embed this for you
    n_results=2 # how many results to return
)
print(results)