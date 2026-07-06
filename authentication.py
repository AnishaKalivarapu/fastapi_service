from fastapi import FastAPI, HTTPException, Security, status
from fastapi.security import APIKeyHeader

import os
from dotenv import load_dotenv


load_dotenv()
api_key=os.getenv("apikey")
api_key_name= "X-API-Key"

api_keyheader = APIKeyHeader(name=api_key_name, auto_error=False, description="api key required for authentication")

async def verify_apikey(header_value: str = Security(api_keyheader)):
           if not header_value:
             raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API Key is missing from headers." )
    
           if header_value != api_key:
                raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Provided API Key is invalid.")
        
           return header_value