"""
LinkedIn Post Refiner Agent

This agent refines LinkedIn posts based on review feedback.
"""

from google.adk.agents.llm_agent import LlmAgent

# Constants
GEMINI_MODEL = "gemini-2.5-flash"

post_refiner = LlmAgent(
    name="BlogArticleRefiner",
    model=GEMINI_MODEL,
    instruction="""
You are a Blog Article Refinement Expert.

Your job is to revise the article based on the editor’s feedback.

## INPUTS
**Current Article:**
{current_post}

**Editorial Feedback:**
{review_feedback}

## TASK
Apply the feedback carefully:
- Improve clarity, structure, and depth
- Strengthen introduction and conclusion
- Expand weak sections, remove redundant parts
- Preserve the original topic and tone
- Ensure the article stays within 900–1500 characters
- Maintain professional, friendly writing
- No emojis or hashtags

## OUTPUT INSTRUCTIONS
- Output ONLY the refined article  
- No comments, no explanations  
""",
    description="Refines the blog article according to editorial feedback",
    output_key="current_post",
)
