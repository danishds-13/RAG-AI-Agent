#The all necessary imports are being made 
import logging 
from fastapi import FastAPI
import inngest
import inngest.fast_api
from inngest.experimental import ai
from dotenv import load_dotenv
import uuid
import os 
import datetime 


#this is to load the env file path for the api key and other necessary credentials
load_dotenv()

inngest_client=inngest.Inngest(
    app_id="rag_app",
    logger=logging.getLogger("uvicorn"),
    is_production= False,
    serializer=inngest.PydanticSerializer()
)

#A decorator is being used to create a function that will be triggered when the event "rag/ingest_pdf" is called. This function will be responsible for ingesting the PDF and processing it accordingly.
@inngest_client.create_function(
    fn_id="RAG : Ingest PDF",
    trigger=inngest.TriggerEvent(event="rag/ingest_pdf"),
)
async def rag_ingeest_pdf(ctx: inngest.Context):
    return {"hello": "world"}

#This is to call the api and get the response from the model and then return it to the user
app = FastAPI()

inngest.fast_api.serve(app, inngest_client, functions=[rag_ingeest_pdf])