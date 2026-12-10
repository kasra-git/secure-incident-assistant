Successfully created 1526 chunks from 31 documents.
============================================================
TASK 4 DEMO: ReAct Agent with Tools & Memory
============================================================

--- DEMO 1: Normal Question (Tool Call) ---
Answer: The CVE exploited on the Confluence server was CVE-2023-22527.
Tool Calls: [{'tool': 'search_knowledge_base', 'input': 'Confluence server'}, {'tool': 'search_knowledge_base', 'input': 'CVE-2023-22527'}]

--- DEMO 2: Follow-up Question (Memory) ---
Answer: Insufficient evidence in the provided documents to answer this question.
Tool Calls: [{'tool': 'search_knowledge_base', 'input': '"SMB shares" and "CVE-2023-22527"'}, {'tool': 'search_knowledge_base', 'input': '"Invoke-Sharefinder"'}, {'tool': 'get_document', 'input': 'dfir_005'}]

--- DEMO 3: Unanswerable Question (Refusal) ---
Answer: Insufficient evidence in the provided documents to answer this question.
Tool Calls: [{'tool': 'search_knowledge_base', 'input': '"APT29" and "firewall rule"'}, {'tool': 'search_knowledge_base', 'input': '"APT29" and "firewall rule"'}, {'tool': 'get_document', 'input': 'dfir_003 (the document that mentioned the uncommon firewall rule)'}]

--- DEMO 4: Document Retrieval Tool ---
Answer: Insufficient evidence in the provided documents to answer this question.
Tool Calls: [{'tool': 'get_document', 'input': 'dfir_001'}, {'tool': 'search_knowledge_base', 'input': 'dfir_001'}, {'tool': 'search_knowledge_base', 'input': 'none (no specific query needed at this point)'}]

============================================================
DEMO COMPLETE
============================================================
