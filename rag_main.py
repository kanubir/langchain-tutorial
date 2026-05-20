import os

from secret_key import openai_api_key
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# ------------------------------------------------------------------
# 1. Set OpenAI API key
# ------------------------------------------------------------------
os.environ['OPENAI_API_KEY'] = openai_api_key

# ------------------------------------------------------------------
# 2. Load the text document
# ------------------------------------------------------------------
loader = TextLoader("rag_data.txt", encoding="utf-8")
documents = loader.load()

# ------------------------------------------------------------------
# 3. Split the document into chunks
# ------------------------------------------------------------------
text_splitter = CharacterTextSplitter(
    chunk_size=500, 
    chunk_overlap=50
)
docs = text_splitter.split_documents(documents)

# ------------------------------------------------------------------
# 4. Create embeddings
# ------------------------------------------------------------------
embeddings = OpenAIEmbeddings()

# ------------------------------------------------------------------
# 5. Create a vector store
# ------------------------------------------------------------------
vector_store = FAISS.from_documents(docs, embeddings)

# ------------------------------------------------------------------
# 6. Create retriever
# ------------------------------------------------------------------
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

# ------------------------------------------------------------------
# 7. Create LLM
# ------------------------------------------------------------------
llm = ChatOpenAI(
    model='gpt-5.4',
    temperature=0
)

# ------------------------------------------------------------------
# 8. Create a prompt template
# ------------------------------------------------------------------
prompt = ChatPromptTemplate.from_template(
    """ You are a helpful assistant.
    Use only the provided context to answer the question.
    If the answer is not in the context, say: "I could not find that in the document.

    Context: 
    {context}

    Question: 
    {question}
    """
)

# ------------------------------------------------------------------
# 9. Start question-answer loop
# ------------------------------------------------------------------
print("RAG app is ready. Type 'exit' to stop.\n")

while True:
    question = input("Enter your question: ")
    if question.lower() == 'exit':
        print("Exiting the RAG app. Goodbye!")
        break

    # Retrieve relevant chunks
    retrieved_docs = retriever.invoke(question)
    context = "\n\n".join([doc.page_content for doc in retrieved_docs])

    # Build chain
    chain = prompt | llm | StrOutputParser()
    
    # Get response
    response = chain.invoke({
        "context": context, 
        "question": question
    })

    print("\nAnswer:")
    print(response)
    print("\n" + "-" * 60 + "\n")
    