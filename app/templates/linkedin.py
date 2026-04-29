from app.templates.base import PromptTemplate


LINKEDIN_POST_TEMPLATE = PromptTemplate("""
Write a professional LinkedIn post about {topic}.

Rules:
- Use storytelling
- Keep it insightful
- Add value
- End with a question
""")