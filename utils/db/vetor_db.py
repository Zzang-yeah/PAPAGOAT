import os
import shutil
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from utils.util import Utils

class DBHandler:
    def __init__(self):
        self.db_path = "data/vector_db/db"
        self.collection_name = "papers"
        self.embedding_model = SentenceTransformerEmbeddingFunction(model_name='BAAI/bge-small-en-v1.5')
        self.config = Utils().config

        if os.path.exists(self.db_path) and os.listdir(self.db_path):
            print(f'[INFO] Existing DB found at {self.db_path}. Loading...')
            self.client = chromadb.PersistentClient(path=self.db_path)
            self.collection = self.client.get_collection(
                name = self.collection_name,
                embedding_function= self.embedding_model
            )
        else:
            print(f'[INFO] No DB found. Creating new DB at {self.db_path}...')
            self.create_db()

    def create_db(self):
        self.client = chromadb.PersistentClient(path = self.db_path)

        self.collection = self.client.create_collection(
            name = self.collection_name,
            embedding_function= self.embedding_model
            )
        print('[INFO] New DB created.')

    def delete_db(self):
        if os.path.exists(self.db_path):
            shutil.rmtree(self.db_path)
            print(f'[INFO] DB aat {self.db_path} deleted.')
        else:
            print('[WARN] No DB to delete.')
        
    def insert_db(self, ids, chunks, metadatas = None):
        """
        data insert in db.
        ids : list[str]
        chunks : list[str]
        metadatas : list[dict] or None
        """
        self.collection.add(ids=ids, documents=chunks, metadatas=metadatas)
        print(f'[INFO] Inserted {len(chunks)} chunks into DB.')
    
    def query_db(self, query):
        """
        Retrieve the chunk related to the input query from the vector DB.
        query : str
        """
        return self.collection.query(query_texts=[query], n_results=self.config['top_k'])