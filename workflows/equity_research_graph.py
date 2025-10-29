from langgraph.graph import StateGraph, END, START
from typing import Dict, Any, List, TypedDict

from agents.data_retrieval import DataRetrievalAgent
from agents.document_retrieval import DocumentRetrievalAgent
from agents.analysis import AnalysisAgent
from agents.comparison import ComparisonAgent
from agents.peer_finder import PeerFinderAgent
from agents.report_generator import ReportGeneratorAgent


class EquityResearchState(TypedDict):
  ticker: str
  peers: List[str]
  structured_data: Dict[str, Any]
  peer_data: List[Dict[str, Any]]
  retrieved_docs: List[Dict[str, Any]]
  analysis_result: Dict[str, Any]
  comparison_result: Dict[str, Any]
  report_md: str


peer_agent = PeerFinderAgent()
data_agent = DataRetrievalAgent()
doc_agent = DocumentRetrievalAgent()
analysis_agent = AnalysisAgent()
comparison_agent = ComparisonAgent()
report_agent = ReportGeneratorAgent()

# Node: find peers automatically
def find_peers(state: EquityResearchState):
  print(state)
  print(state["ticker"])
  peers = peer_agent.find_peers(state["ticker"])
  print(f"Found peers for {state['ticker']}: {peers}")
  return {"peers": peers}

# Node: fetch main company data
def fetch_company_data(state: EquityResearchState):
  structured_data = data_agent.fetch_basic_financials(state["ticker"])
  peer_data = [data_agent.fetch_basic_financials(p["ticker"]) for p in state["peers"]]
  return {"structured_data": structured_data, "peer_data": peer_data}

# Node: retrieve related documents
def retrieve_docs(state: EquityResearchState):
  docs = doc_agent.search_documents(f"{state["ticker"]} quarterly report and risk factors", limit=5)
  return {"retrieved_docs": docs}

# Node: perform analysis
def perform_analysis(state: EquityResearchState):
  result = analysis_agent.handle(state["structured_data"], state["retrieved_docs"])
  return {"analysis_result": result}

# Node: compare peers
def compare_peers(state: EquityResearchState):
  items = [{"ticker": state["ticker"], "structured": state["structured_data"]}] + [
    {"ticker": p["ticker"], "structured": s} for p, s in zip(state["peers"], state["peer_data"])
  ]
  comparison = comparison_agent.handle(items)
  return {"comparison_result": comparison}

# Node: generate final report
def generate_report(state: EquityResearchState):
  comparison_table = state["comparison_result"]["table"].to_markdown(index=False)
  print("Generating report markdown...")
  print(comparison_table)
  md = report_agent.generate_markdown(state["ticker"], state["analysis_result"], comparison_table, state["retrieved_docs"])
  return {"report_md": md}


def create_equity_research_graph():
  graph = StateGraph(EquityResearchState)

  # Add nodes
  graph.add_node("find_peers", find_peers)
  graph.add_node("fetch_company_data", fetch_company_data)
  graph.add_node("retrieve_docs", retrieve_docs)
  graph.add_node("perform_analysis", perform_analysis)
  graph.add_node("compare_peers", compare_peers)
  graph.add_node("generate_report", generate_report)

  # Define flow
  graph.add_edge(START, "find_peers")
  graph.add_edge("find_peers", "fetch_company_data")
  graph.add_edge("fetch_company_data", "retrieve_docs")
  graph.add_edge("retrieve_docs", "perform_analysis")
  graph.add_edge("perform_analysis", "compare_peers")
  graph.add_edge("compare_peers", "generate_report")
  graph.add_edge("generate_report", END)

  return graph.compile()

def invoke_equity_research(ticker: str):
  graph = create_equity_research_graph()
  
  initial_state = EquityResearchState(
    ticker=ticker,
    peers=[],
    structured_data={},
    peer_data=[],
    retrieved_docs=[],
    analysis_result={},
    comparison_result={},
    report_md=""
  )

  final_state = graph.invoke(initial_state)

  return final_state
