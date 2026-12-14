  1---enterprise rag
      --.venv = virtual environment folder
      --documents folder = to store the pdf ,that we upload during asking and testing
      --src > pdf_app.py = storing code to read the data from pdfs, 
      -pymupdf = it is a library forreading data from pdf docs,since python does not have the capability to read pdf by default,we install this library,this p[kg is installed iside .venv, later we can import the pkg into code]
      --verify installation -- python -m pp show pymupdf
        Name: pymupdf
        Version: 2.2
        Summary: A high performance Python library for data extraction, analysis, conversion & manipulation of PDF (and other) documents.
    -- document search.py = the code inside this functions like, when a user asks questions,thecode should fetch the data rom pdf as per the ask like o/p = answer, source name,page number/ our pgm should follow the logic/design as read>extract>take question>search the text needed>show the o/p

    --Why create a separate file?
        Because each file should have a clear responsibility.
        --pdf_reader.py → Reads PDF documents.
        --document_search.py → Searches information inside documents.
        --app.py → Will eventually connect everything.
        This makes your application easier to understand and maintain.

        --app_LESSSON4_BACKUP.PY IS ILE WHEN We were created durng learning,dong lesson 4
        --.env is a file to store the api keys
        --.gitignore is a file which tells computer not to upload the mentioned files and folders inside oF it to github from local computer folder
        --dotenv = Environment Loading: python-dotenv module  reads the variables inside that .env file and loads them into your computer's environment variables so your Python code can securely access them using os.getenv("OPENAI_API_KEY"). with out pushingdirectly to github or any repositories
       -- openai pkg = The openai library is the official Python package provided by OpenAI. In your RAG application, it is used to communicate directly with OpenAI's AI models/llms/servers to perform  tasks(mainly 2)

       --moving onto 6th lesson, which is storing embddings in chroma db instead of storing embeddings in temp streamlit memory to prevent restoring embeddings evertime we pload  pdf


        --chroma_test.py is a file has the code which will try to store the embeddings, The key improvement: We only need to generate document embeddings again when the document is new or its indexed content changes.

        --vector_store.py is a file ,helpsin to  Create a Reusable Vector Database Module, this does 3 things /1=store_chunks() --Save document chunks and embeddings /2=search_documents() --Retrieve similar chunks /3= document_exists() --Check whether a PDF is already indexed

        --lesson4,5,6 backups why? =Why create a backup?
           If something breaks while adding reliability features, you can restore the previous working version.

           --chunking.py = previously in lesson_6 bkp code there is a function called def create_chunks(pages) , which will create chunks but it cant connect the sentensces, so to connect the sentences clearly, we created chunking.py file to prevent the missing of meaning, by cretaing this file , we will remove the 3 rd step from app.py file and add the import step at the top

           --testquestions.csv==questions to test
           --cloud_app.py is a file to deploy the application to cloud, app.py is file code where we can show it to managers locally from our computers


