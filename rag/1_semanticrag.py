import argparse
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

from langchain_core.documents import Document
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.tools.retriever import create_retriever_tool
from langchain.agents import create_agent

from langchain.agents.middleware import ModelCallLimitMiddleware
from langchain.agents.middleware import ToolCallLimitMiddleware


CHUNK_SIZE = 256

#Create a rag for my sample codebase

def load_codebase(repo_path: str, max_files: int = 2000) -> list:
    """Load Python files from repo_path, skipping common large dirs and limiting file count.

    This prevents scanning virtualenvs, .git, node_modules, and other noisy folders.
    """
    EXCLUDE_DIRS = {'.venv', 'venv', 'env', 'node_modules', '.git', '__pycache__'}
    docs = []
    files_seen = 0
    for path in Path(repo_path).rglob("*.py"):
        # skip files in excluded directories
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        docs.append(Document(page_content=text, metadata={"source": str(path)}))
        files_seen += 1
        if files_seen >= max_files:
            print(f"Reached max_files limit ({max_files}). Stopping file discovery.")
            break
    return docs




def chunk_code(docs: list) -> list:
    # Use a simple splitter fallback if from_language API is unavailable
    try:
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=Language.PYTHON,
            chunk_size=CHUNK_SIZE,
            chunk_overlap=32,
        )
    except Exception:
        splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=32)
    return splitter.split_documents(docs)




def build_vector_store(chunks: list) -> Chroma:
   embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
   return Chroma.from_documents(chunks, embedding=embeddings)




def build_agent(vector_store: Chroma):
   retriever_tool = create_retriever_tool(
       vector_store.as_retriever(search_kwargs={"k": 1}),
       name="search_codebase",
       description="Search the codebase for relevant functions, classes, or logic.",
   )
   llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
   return create_agent(
       llm, tools=[retriever_tool],
       system_prompt=(
           "You are a senior engineer. Always use search_codebase before answering. "
           "Reference specific file and function names. "
           "If not found say 'I could not find that in the codebase'."
       ),
       middleware=[
           ModelCallLimitMiddleware(run_limit=2, exit_behavior="end"),
           ToolCallLimitMiddleware(tool_name="search_codebase", run_limit=1, exit_behavior="end")
       ]

   )




if __name__ == "__main__":


   parser = argparse.ArgumentParser()
   parser.add_argument("--repo", default=str(Path(__file__).parent.parent / "sample_project"))
   args = parser.parse_args()
   repo_path = str(Path(args.repo).resolve())




   
   
   docs = load_codebase(repo_path)
   if not docs:
       print(f"No Python files found in repo path: {repo_path}. Please check the --repo path and try again.")
       raise SystemExit(1)
   chunks = chunk_code(docs)
   if not chunks:
       print("No chunks were created from the documents. Check CHUNK_SIZE, chunk_overlap and the splitter configuration.")
       raise SystemExit(1)
   print(f"Loaded {len(docs)} files → {len(chunks)} chunks (chunk_size={CHUNK_SIZE})")


   vector_store = build_vector_store(chunks)
   agent = build_agent(vector_store)






   print("Ready. Ask your question. Type 'exit' to quit")
   while True:
       question = input("\nYou: ").strip()
       if not question or question.lower() in ("exit", "quit"):
           break

       try:
           for step in agent.stream(
               {"messages": [{"role": "user", "content": question}]},
               stream_mode="values",
           ):
               last_msg = step["messages"][-1]
               if not getattr(last_msg, "tool_calls", None):
                   print(f"Agent: {last_msg.content}")
       except Exception as e:
           # LLM call failed (rate-limited or other). Fall back to simple retrieval to aid testing.
           print(f"Agent failed: {type(e).__name__}: {e}")
           try:
               retriever = vector_store.as_retriever(search_kwargs={"k": 3})
               docs = None
               if hasattr(retriever, "get_relevant_documents"):
                   docs = retriever.get_relevant_documents(question)
               elif hasattr(retriever, "get_documents"):
                   docs = retriever.get_documents(question)
               elif callable(retriever):
                   docs = retriever(question)
               if not docs:
                   print("Fallback: no retrieved documents.")
               else:
                   print("Fallback: top documents:")
                   for d in docs[:3]:
                       # support Document-like or dict-like results
                       src = None
                       if hasattr(d, 'metadata') and isinstance(d.metadata, dict):
                           src = d.metadata.get('source')
                       elif isinstance(d, dict):
                           src = d.get('metadata', {}).get('source')
                       content = getattr(d, 'page_content', None) or getattr(d, 'content', None) or str(d)
                       print(f"- {src}: {content[:400].replace('\n', ' ')}")
           except Exception as e2:
               print(f"Fallback retrieval failed: {type(e2).__name__}: {e2}")
