    
   ####  RAG - Retrival agumented Generation 
   RAG is a reterival arugmented generation system. It is a knowledgebase for a AI system. The overall RAG preparation and using of RAG is divided into two types of pipleline. 

   1. Document ingestion: we called it Offline RAG.  
   2. Query Retrival : We called in OnLine RAG.

Let's discuss both the RAG in detail. 

Document ingestion (Offline RAG)

```
Docuement Ingestion 
(PDF,HTML,DOC,Database)
     ↓
Document Extration and Cleaning
(ETL pipeeline)
     ↓
Chunkings
divide the document based on suitable chunking stratigies
(300 to 400) 
   token
     ↓
Meta data enrichment
(adding meta data information to each of chunking like 
document_id,date,page_no,department,access_permission)
    ↓
Create Embedding
(embedding is converting the chunking into numberical values. choose the correct type of embedding model)
    ↓
Store original text embedding and meta data into the vector database

```

Retrival generation pipeline 

Retrival generation pipeline is getting the correct information from database. 

```
User Query  
   ↓
Convert the query into embedding 
   ↓

Retrive the embedding from vector database
(use BM25 and sematic search)
   ↓
Reranking 
   ↓
 Tok-k
   ↓
Meta data filtering
   ↓
Context window(prepare the informaton with LLM)
   ↓
Grounding
checking the information is based on interval document or not    
```

Important 


- Conversation history: Maintain context from previous questions.
- Query rewriting: Convert ambiguous questions into better search queries.
- User context: Include user-specific information where authorized.
- Security instructions: Prevent prompt injection from retrieved documents.
- Token budget management: Ensure context fits within the model's context window.

- Versioning: Track prompt versions and evaluate changes.

--- 

Question 1 : A user asks a question, but the LLM returns an incorrect answer even though the correct information exists in the PDF.


Ans : Debug following points : 



1. Chunkings : maybe main contain is clipped, check the chunk size and overlaping size. The ideal chunk size is 350-400 and overlapping size is 50 tokens. verify the correct chunking stragites. 
2. Meta-data enrichment : well structure metadata is added with the chunkings or not. 
3. Embedding consistency: Make sure the same embedding model is choosen during the document ingestion and retrival
4. Retrieval quality:  Check weather correct document chunks are retrive in top-k
5. LLM generation: If the correct chunks are retrieved but the answer is wrong, investigate the prompt, context construction, context truncation and hallucination.

Question 2 : RAG application retrieves the correct document chunks, but the LLM still generates an incorrect answer.

Ans : I will check the prompt is contructed correct or not

1. prompt structure : I will check weather the prompt is correctly written or not. 
The RAG prompt structure are 

```
RAG prompt = System instruction + Reterived Context + user query+ grounding instruction + output format
```
2. Context construction : I will reterive chunks are correctly formated and passed to LLM. 

```
Retrive chunks (Well structure) + passed to LLM
```
3. Context trunktion : make sure that chunks is not getting cliped because of token limit. 
4. Hallocination : Add the explicit instruction "Idon't know" if the content is not avaiable. 
5. Temperature : use the lower temperature , if the factual information is required. 
6. Output validation: validate the generated output with the acutal document citation. 

Question 3  Suppose you have 10,000 PDF documents that need to be ingested into a RAG application.

Ans : For 10,000 documents, I would design an asynchronous, batch-based ingestion pipeline rather than processing all documents sequentially.

Recommended approch : 
1. Document discovery: Read all the 10,000 document and register there meta data in database. 
2. Queue based processing : Pushed the document ids into a message queue such as Kafka,RabbitMQ or currently. 
3. Parallel workers : Multiple workers consume documents from the queue and process them.
4. Extract Text: Extract the text from PDF using PyMuPDF or an OCR service for scanned PDFs. 
5. Batch embeddings : Generate embeddings in batches instead of making indivual API calls for every chunk. 
6. chunking : split extraced text into chucking using appropiate token size and overlaping. 
7. Vector storage : store embeddings with document ids, chunks ids and meta data in a vector database. 
8. Monitoring : Tracks success, faliure , retries and processing status. 

```
                  10000 PDF documents 
                         ↓
              Document Registry + Metadata
                        ↓
                   Message Queue such as Kafka, RabbitQ
                        ↓

         Worker 1  Worker 2  Worker 3 Worker 4 Worker 5
                       ↓
                Extract  → Chunk  → batch Embeddings 
                         ↓
                Vector database  
``` 











