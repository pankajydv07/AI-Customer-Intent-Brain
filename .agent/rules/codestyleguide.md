---
trigger: always_on
---

# WORKSPACE RULES — AI Customer Intent Brain Project

1. Follow this folder structure as the foundation:
backend/
 └── app/
      ├── main.py
      ├── routers/
      ├── services/
      ├── models/
      ├── db.py

ml/
 └── intent_classifier/
       ├── train_intent_model.py
       ├── model/

frontend/
 └── app/
      ├── chat/
      ├── email/
      ├── admin/dashboard/

2. You may add more files/folders ONLY if:
   - They follow proper modular engineering patterns.
   - They contribute to intent classification, RAG, LLM orchestration, tools, or UI.

3. Every feature must be implemented with:
   - clear separation of concerns (router ↔ service ↔ model ↔ db),
   - APIs following REST standards,
   - clean, typed, consistent code.

4. When adding a new module:
   - create models first,
   - then services,
   - then routers,
   - then tests/docs.

5. Execution order for building the project autonomously:
   1) Backend skeleton
   2) Intent dataset + classifier
   3) RAG with Supabase
   4) Fintech tool APIs
   5) Orchestrator (LLM + tools + intent + RAG)
   6) Frontend chat + email + admin dashboards
   7) Logging + analytics
   8) README + documentation

6. The agent must independently:
   - plan the next step,
   - execute it,
   - verify correctness,
   - then proceed to the next task automatically.

7. All code must be consistent with prior files & earlier architecture.
