from fastapi import FastAPI, HTTPException, status,Depends
from authentication import verify_apikey
from model import input_text,output_text,metadata_input,metadata_output,Health_response,StatusType
from services import processed_text,metadata_outputservice

app=FastAPI()



@app.get('/health', response_model= Health_response, description= "gives the current status of the service, no authentication required")
async def health():
    return Health_response(
         status=StatusType.success,
         service= "AI text processor",
         version="1.0.0"
    )


@app.post('/process_text',response_model=output_text,description= "gives processed output from the llms by accepting user queries")
async def process_text(request:input_text, api_key:str =Depends(verify_apikey)):
    return await processed_text(request)


@app.post('/metadata', description="accepts user query and gives statistical outputs")
async def metadata_text(request:metadata_input, api_key:str=Depends(verify_apikey)):
    return await metadata_outputservice(request)