from logging import config
from pymongo import MongoClient
from pymongo.server_api import ServerApi

def get_database():
    try:
        # Your MongoDB connection string
        uri = config.MONGODB_URI
        
        # Create client
        client = MongoClient(uri, server_api=ServerApi('1'))
        
        # Test connection
        client.admin.command('ping')
        print("Connected to MongoDB!")
        
        # Return database instance
        return client.get_database("pii_database")
    
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        raise

# Test connection
if __name__ == "__main__":
    db = get_database()