# qna-bot

## Run with Docker

1. If you don't already have a `.env` file, create one from `.env.example`, then set `GOOGLE_API_KEY` to your Gemini API key:

   ```sh
   cp .env.example .env
   ```

2. Build and start the app:

   ```sh
   docker compose up --build
   ```

3. Open <http://localhost:3007> on the VM. The port is bound to the VM's localhost only.

Stop the app with `docker compose down`.
