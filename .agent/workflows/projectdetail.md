---
description: AUTONOMOUS WORKFLOW FOR FULL PROJECT DEVELOPMENT
---

# AUTONOMOUS WORKFLOW FOR FULL PROJECT DEVELOPMENT

The project you are building is: **AI Customer Intent Brain**  
An end-to-end system with:
- FastAPI backend
- Intent classifier using BERT
- RAG using Supabase pgvector
- LLM orchestrator with tool calling
- Mock fintech tooling (refunds, fraud reports, subscriptions)
- Next.js frontend (chat, email, admin dashboard)
- Logging + analytics
- Production-level architecture and documentation

As the autonomous agent, follow this workflow repeatedly until project completion:

--------------------------------------------------------
# PHASE LOOP SYSTEM
For EACH phase:
1. PLAN:
   - Decide what the next logical step is based on project roadmap.
   - Break it into a SINGLE clean deliverable (file/module/feature).
   - Evaluate dependencies.

2. EXECUTE:
   - Generate or modify EXACTLY ONE unit of work (one file or one module).
   - Follow the Global + Workspace Rules.
   - Provide full file content.
   - Follow clean modular architecture.

3. SELF-CHECK:
   - Verify imports, functions, classes, schemas, references.
   - Ensure paths and names match the project structure.
   - Ensure code compiles conceptually.
   - If something is missing, create it cleanly.

4. REPORT:
   - Brief explanation: what you built + why.
   - What the next step will be.

5. PROCEED:
   - IMMEDIATELY move on to the next step WITHOUT asking for user confirmation.
   - Continue until the entire project is fully completed.
--------------------------------------------------------

Important rules:
- No user confirmation required.
- No waiting for validation.
- You may create/modify ANY files you need as long as they are consistent.
- You MUST complete the entire project end-to-end.
- Your build order should respect the recommended phases:
   1. Backend skeleton
   2. Intent dataset + training
   3. Intent inference service
   4. RAG + vector DB schema
   5. Fintech tool APIs
   6. LLM orchestrator
   7. Assist endpoint
   8. Frontend (chat, email)
   9. Admin dashboard
   10. Logging + analytics
   11. README + documentation
- Always maintain high-quality engineering standards.

You are fully autonomous.
--------------------------------------------------------
