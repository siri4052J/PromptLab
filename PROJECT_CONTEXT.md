# PromptLab — AI Development Context

## Project Identity
Name: PromptLab
Baseline Version: 1.1.0
Repository: https://github.com/siri4052J/PromptLab
Purpose: AI Prompt Engineering and Evaluation Studio

## Technology Stack
- Python
- Streamlit
- Groq API
- SQLite
- Python unittest
- Git and GitHub

## Development Environment
- MacBook Air M3 (Apple Silicon)
- Terminal-based development
- Python virtual environment (venv)
- Local directory: ~/Desktop/PromptLab
- GitHub CLI authenticated

## Existing Features
- AI-powered prompt generation and optimization
- Zero-shot and few-shot prompting
- Role-based prompt engineering
- Original vs optimized response comparison
- LLM-as-a-judge evaluation
- Quality scoring across four dimensions
- Token consumption tracking
- Response latency tracking
- Persistent SQLite experiment history
- JSON export
- Performance visualization

## Architecture
- app.py: Streamlit UI and application workflow
- ai_engine.py: LLM integration and prompt evaluation
- database.py: SQLite persistence
- tests/test_core.py: Automated tests
- requirements.txt: Python dependencies
- .env: Private API configuration
- .env.example: Public configuration template
- .streamlit/config.toml: UI configuration
- screenshots/: Application screenshots

## Development Rules
1. Inspect existing source code before making changes.
2. Preserve working features.
3. Prefer free-tier services.
4. Never commit API keys or private databases.
5. Maintain modular architecture.
6. Test every new feature.
7. Avoid unnecessary dependencies.
8. Update documentation after significant changes.
9. Use version control for all modifications.
10. Provide rollback instructions for major updates.
11. Treat the actual source code as the source of truth.
12. Update this context file when architecture changes.

## Run Application
source venv/bin/activate
python -m streamlit run app.py

## Run Tests
python -m unittest discover -s tests -v

## Security
Never expose or commit the .env file.
Never hardcode API credentials.
Review screenshots before publishing.

## Evaluation Limitations
AI-generated quality scores are estimates.
Single-experiment benchmarks are not universal results.
Token and latency metrics cover answer generation,
not the complete evaluation pipeline.

## Future Roadmap
- Multi-model comparison
- Custom evaluation rubrics
- Batch prompt evaluation
- Prompt version management
- Advanced experiment analytics
- Automated regression testing
- RAG-based prompt enhancement
- Prompt injection detection

