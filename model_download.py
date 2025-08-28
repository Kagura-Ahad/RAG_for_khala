from sentence_transformers import SentenceTransformer

# 1. Download and save the model to a specific folder
print("Downloading and saving embedding model...")
model = SentenceTransformer('all-MiniLM-L6-v2')
model.save('./models/all-MiniLM-L6-v2')
print("Model saved locally.")

# 2. In the main RAG script, point to the local folder
from langchain_community.embeddings import HuggingFaceEmbeddings

# Instead of the model name, provide the path to the folder
local_model_path = './models/all-MiniLM-L6-v2'
embeddings = HuggingFaceEmbeddings(model_name=local_model_path)