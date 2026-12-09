import json
import re
from typing import List, Dict, Any
from langchain_community.llms import Ollama

from agent_tools import search_knowledge_base, get_document

# Initialize LLM
llm = Ollama(model="llama3")

# Session memory
_session_history: List[Dict[str, str]] = []

REACT_SYSTEM_PROMPT = """You are a cybersecurity incident response assistant. You have access to two tools:

1. search_knowledge_base(query: str) - Search the incident knowledge base for relevant documents.
2. get_document(doc_id: str) - Retrieve the full text of a specific document.

You must follow this format exactly:

Thought: [Your reasoning about what to do next]
Action: [The tool name, either "search_knowledge_base" or "get_document"]
Action Input: [The input for the tool]

After receiving an observation, continue with another Thought/Action/Action Input if needed.
When you have enough information, respond with:

Thought: I have enough information to answer.
Final Answer: [Your answer based ONLY on the observations. Include source titles and excerpts.]

RULES:
- If the tools return no relevant information, your Final Answer MUST be exactly: "Insufficient evidence in the provided documents to answer this question."
- Do NOT make up information. Only use what the tools return.
- Maximum 3 tool calls before giving a Final Answer.

Conversation History:
{history}

Current Question: {question}
"""


def _parse_action(text: str) -> Dict[str, str]:
    """Parse the LLM output for Action and Action Input."""
    action_match = re.search(r"Action:\s*(\w+)", text)
    input_match = re.search(r"Action Input:\s*(.+)", text)
    
    if action_match and input_match:
        return {
            "action": action_match.group(1).strip(),
            "input": input_match.group(1).strip()
        }
    return {}


def _parse_final_answer(text: str) -> str:
    """Extract the Final Answer from the LLM output."""
    match = re.search(r"Final Answer:\s*(.+)", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return None


def run_agent(question: str, max_steps: int = 3) -> Dict[str, Any]:
    """
    Run the bounded ReAct loop.
    Returns a dict with 'answer' and 'tool_calls' (for demo purposes).
    """
    global _session_history
    
    # Build history string
    history_str = "\n".join([
        f"User: {h['user']}\nAssistant: {h['assistant']}"
        for h in _session_history[-3:]  # Last 3 turns
    ]) if _session_history else "None"
    
    prompt = REACT_SYSTEM_PROMPT.format(history=history_str, question=question)
    
    tool_calls = []
    current_prompt = prompt
    
    for step in range(max_steps):
        # Get LLM response
        response = llm.invoke(current_prompt)
        
        # Check for Final Answer
        final_answer = _parse_final_answer(response)
        if final_answer:
            # Save to memory
            _session_history.append({"user": question, "assistant": final_answer})
            return {"answer": final_answer, "tool_calls": tool_calls}
        
        # Parse action
        action_data = _parse_action(response)
        if not action_data:
            # LLM didn't follow format, force a final answer
            _session_history.append({"user": question, "assistant": response})
            return {"answer": response, "tool_calls": tool_calls}
        
        # Execute tool
        action = action_data["action"]
        action_input = action_data["input"]
        
        if action == "search_knowledge_base":
            observation = search_knowledge_base.invoke(action_input)
        elif action == "get_document":
            observation = get_document.invoke(action_input)
        else:
            observation = f"Unknown tool: {action}. Available tools: search_knowledge_base, get_document."
        
        tool_calls.append({"tool": action, "input": action_input})
        
        # Append observation to prompt for next iteration
        current_prompt += f"\n{response}\nObservation: {observation}\n"
    
    # Max steps reached without final answer
    fallback = "Insufficient evidence in the provided documents to answer this question."
    _session_history.append({"user": question, "assistant": fallback})
    return {"answer": fallback, "tool_calls": tool_calls}


def clear_memory():
    """Clear the session memory."""
    global _session_history
    _session_history = []