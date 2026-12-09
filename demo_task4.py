from react_agent import run_agent, clear_memory

def main():
    print("=" * 60)
    print("TASK 4 DEMO: ReAct Agent with Tools & Memory")
    print("=" * 60)
    
    # Demo 1: Normal question (triggers tool call)
    print("\n--- DEMO 1: Normal Question (Tool Call) ---")
    result = run_agent("What CVE was exploited on the Confluence server?")
    print(f"Answer: {result['answer']}")
    print(f"Tool Calls: {result['tool_calls']}")
    
    # Demo 2: Follow-up question (shows memory)
    print("\n--- DEMO 2: Follow-up Question (Memory) ---")
    result = run_agent("What tool was used to scan SMB shares in that same incident?")
    print(f"Answer: {result['answer']}")
    print(f"Tool Calls: {result['tool_calls']}")
    
    # Demo 3: Unanswerable question (refusal)
    print("\n--- DEMO 3: Unanswerable Question (Refusal) ---")
    result = run_agent("What is the recommended firewall rule to block APT29?")
    print(f"Answer: {result['answer']}")
    print(f"Tool Calls: {result['tool_calls']}")
    
    # Demo 4: Show document retrieval tool
    print("\n--- DEMO 4: Document Retrieval Tool ---")
    result = run_agent("Show me the full details of document dfir_001.")
    print(f"Answer: {result['answer']}")
    print(f"Tool Calls: {result['tool_calls']}")
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETE")
    print("=" * 60)

if __name__ == "__main__":
    clear_memory()
    main()