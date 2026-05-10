This code creates a FastAPI backend integrated with Inngest for handling asynchronous AI/RAG workflows.
The load_dotenv() function loads environment variables such as API keys from the .env file.
inngest.Inngest() initializes the Inngest client used to manage event-driven background tasks.
The decorator @inngest_client.create_function() registers a workflow function that listens for the event rag/ingest_pdf.
When this event is triggered, the function rag_ingest_pdf() executes asynchronously in the background.
Currently, the function only returns a test JSON response { "hello": "world" }.
FastAPI() creates the web API server application.
inngest.fast_api.serve() connects Inngest with the FastAPI app and exposes the registered functions as event handlers.
This architecture is commonly used in RAG systems where PDF ingestion, chunking, embedding generation, and vector database storage happen asynchronously without blocking API requests