
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import os
import sys

# Add parent directory to path to allow imports from core
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.embeddings import EmbeddingService
from core.vector_store import VectorStore
from core.parser import parse_file

app = FastAPI(title="AI Resume Screener")

# Initialize services
embedding_service = EmbeddingService()
vector_store = VectorStore()

class MatchResult(BaseModel):
    id: str
    score: float
    metadata: dict

@app.post("/upload_resume")
async def upload_resume(file: UploadFile = File(...)):
    try:
        content = await file.read()
        text = parse_file(content, file.filename)
        
        # Create embedding
        vector = embedding_service.get_embedding(text)
        
        # Store in Pinecone
        vector_store.upsert_vectors([{
            "id": file.filename,
            "values": vector,
            "metadata": {"filename": file.filename, "text_preview": text[:200]}
        }])
        
        return {"message": "Resume uploaded and indexed successfully", "filename": file.filename}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/match")
async def match_resumes(file: UploadFile = File(...), top_k: int = 5):
    try:
        content = await file.read()
        jd_text = parse_file(content, file.filename)
        
        # Create embedding for JD
        query_vector = embedding_service.get_embedding(jd_text)
        
        # Query Pinecone
        results = vector_store.query_vectors(query_vector, top_k=top_k)
        
        matches = []
        for match in results['matches']:
            matches.append(MatchResult(
                id=match['id'],
                score=match['score'],
                metadata=match['metadata']
            ))
            
        return {"matches": matches}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
