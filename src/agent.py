from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.agents.middleware import wrap_model_call, ModelRequest, ModelResponse
from langchain.tools import tool
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from dotenv import load_dotenv
load_dotenv()

def RAG_agent():
    file_path = "data/doc.pdf"
    loader = PyPDFLoader(file_path)
    docs = loader.load()
    #print(len(docs))
    #print(f"Total characters: {len(docs[0].page_content)}")
    #print(docs[0].page_content[:500])
    #print(docs[0].metadata)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,  # chunk size (characters)
        chunk_overlap=50,  # chunk overlap (characters)
        add_start_index=True,  # track index in original document
    )
    all_splits = text_splitter.split_documents(docs)
    #print(f"Split document into {len(all_splits)} sub-documents.")
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vector_store = InMemoryVectorStore(embeddings)
    document_ids = vector_store.add_documents(documents=all_splits)


    # RAG tool
    @tool(response_format="content_and_artifact")
    def retrieve_context(query: str):
        """Retrieve information to help answer a query."""
        retrieved_docs = vector_store.similarity_search(query)
        serialized = "\n\n".join(
            (f"Source: {doc.metadata}\nContent: {doc.page_content}")
            for doc in retrieved_docs
        )
        return serialized, retrieved_docs


    basic_model = ChatOpenAI(model="gpt-4.1-mini")
    advanced_model = ChatOpenAI(model="gpt-4.1")

    @wrap_model_call
    def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
        #Choose model based on conversation complexity.
        message_count = len(request.state["messages"])

        if message_count > 10:
            # Use an advanced model for longer conversations
            model = advanced_model
        else:
            model = basic_model

        return handler(request.override(model=model))

    # Add instructions for the agent in the prompt
    prompt = (
        "You have access to a tool that retrieves context from a pdf document. "
        "Use the tool to help answer user queries."
    )


    rag_agent = create_agent(
        model=basic_model,  # Default model
        tools=[retrieve_context],
        middleware=[dynamic_model_selection],
        system_prompt=prompt
    )
    return rag_agent

