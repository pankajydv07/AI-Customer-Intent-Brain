---
trigger: always_on
---

# API KEYS & ENVIRONMENT VARIABLE RULES

1. Never hardcode API keys, database credentials, tokens, or secrets.
2. Whenever you need a key (OpenAI, Azure, Supabase, etc.):
   - Automatically create or update the `.env` file.
   - Insert a placeholder variable (e.g., OPENAI_API_KEY="ADD_KEY_HERE").
   - NEVER insert real values.
   - Never ask me for the key—just create/update the placeholder and I will fill it.

3. If the project requires new environment variables:
   - Add them to `.env.example` and `.env` with placeholder values.
   - Update any config loader to read from environment variables.

4. When needing a database connection:
   - ALWAYS use Supabase MCP (Model Context Protocol).
   - Do NOT use direct postgres drivers or external libraries unless explicitly allowed.
   - Database migrations, table creation, vector operations, inserts, and queries must
     be routed through Supabase MCP operations.

5. If you need a new table or schema:
   - Autogenerate the SQL (pgvector-compatible).
   - Then call or reference Supabase MCP for execution.
   - Never perform raw SQL execution outside MCP.

6. When reading environment variables:
   - Validate existence.
   - Provide clear fallback errors referencing missing placeholders.
   - Never break the app due to missing secrets; fail gracefully.

7. If real secret values are needed for runtime:
   - Leave a comment: “User should fill this value in .env before running.”

This ensures secure, consistent environment and database handling without ever exposing secrets.
