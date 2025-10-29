import sys
from workflows.equity_research_graph import create_equity_research_graph, EquityResearchState

def main():
  ticker = sys.argv[1]
  print(f"Generating equity research report for {ticker}...")
  
  graph = create_equity_research_graph()

  state = EquityResearchState(
    ticker=ticker,
    peers=[],  # auto-filled
    structured_data={},
    peer_data=[],
    retrieved_docs=[],
    analysis_result={},
    comparison_result={},
    report_md=""
  )

  final_state = graph.invoke(state)
  with open(f"report_{final_state["ticker"]}.md", "w") as f:
    f.write(final_state["report_md"])

  print(f"Report generated for {final_state["ticker"]}: report_{final_state["ticker"]}.md")

if __name__ == "__main__":
  main()
