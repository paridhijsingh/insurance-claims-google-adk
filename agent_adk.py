"""
Module: agent_adk.py
System: Insurance Claims Resolution Framework
Component: Step 4 - Google ADK Hierarchical Planner-Executor Pattern

Description:
    Implements a supervisor-worker architecture. The 'Planner' agent decomposes
    the claim into tasks, and 'Worker' agents execute specific tool operations.
"""

import asyncio
from schemas import ClaimSubmission, SystemState
from mock_tools import policy_lookup_api, fraud_check_api, ocr_extraction_tool

# --- Planner Agent ---
async def planner_agent(claim: ClaimSubmission):
    print(f"\n🧠 [Planner] Decomposing claim {claim.claim_id} into sub-tasks...")
    tasks = ["verify_policy", "parse_documents", "evaluate_fraud"]
    results = {}
    
    # Delegate tasks to specialized workers
    for task in tasks:
        results[task] = await worker_agent(task, claim)
    
    return results

# --- Executor (Worker) Agent ---
async def worker_agent(task_name: str, claim: ClaimSubmission):
    print(f"⚙️ [Worker] Executing assigned task: {task_name}")
    
    if task_name == "verify_policy":
        return await policy_lookup_api(customer_id=claim.customer_id)
    elif task_name == "parse_documents":
        return await ocr_extraction_tool(document_name=claim.documents[0])
    elif task_name == "evaluate_fraud":
        return await fraud_check_api(customer_id=claim.customer_id, estimated_damage=claim.estimated_damage)

# --- Orchestrator ---
async def run_google_adk_agent():
    print("==========================================================")
    print("🏢 RUNNING GOOGLE ADK HIERARCHICAL PLANNER-EXECUTOR       🏢")
    print("==========================================================")
    
    # Add the missing fields 'policy_type' and 'incident_description'
    claim = ClaimSubmission(
        claim_id="CLM-4004",
        customer_id="CUS-921",
        policy_type="Auto", 
        incident_description="Rear-end collision at intersection.",
        estimated_damage=4800.50,
        documents=["repair_invoice.pdf"]
    )
    
    final_plan = await planner_agent(claim)
    
    print("\n==========================================================")
    print("✅ HIERARCHICAL ARCHITECTURE EXECUTION COMPLETE           ✅")
    print("==========================================================")

if __name__ == "__main__":
    asyncio.run(run_google_adk_agent())