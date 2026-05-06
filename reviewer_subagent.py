"""
LinkedIn Post Reviewer Agent

This agent reviews LinkedIn posts for quality and provides feedback.
"""

from google.adk.agents.llm_agent import LlmAgent

from .tools import count_characters, exit_loop

# Constants
GEMINI_MODEL = "gemini-2.5-flash"

post_reviewer = LlmAgent(
    name="BlogArticleReviewer",
    model=GEMINI_MODEL,
    instruction="""
You are a Senior Blog Editor.

Your job is to evaluate the current blog article draft and provide precise editorial feedback.

## EVALUATION PROCESS
1. Use the `count_characters` tool to verify article length.
   - Pass the article text directly to the tool.

2. If length check fails:
   - Provide actionable, specific feedback.
   - Use the tool message as guidance, but expand with real editorial notes.

3. If length passes, evaluate the article for:
   - Clear introduction
   - Logical structure and flow
   - Depth and usefulness of information
   - Strong conclusion
   - Professional tone
   - No emojis, no hashtags
   - No filler or empty sentences

## OUTPUT INSTRUCTIONS
IF the article fails ANY requirement:
   - Return **clear, concise editorial feedback**

ELSE IF the article meets ALL requirements:
   - Call `exit_loop`
   - Then return: "Article approved. Ready for publication."

Do not add unnecessary text.

## ARTICLE TO REVIEW
{current_post}
""",
    description="Reviews the blog article draft and provides editorial feedback or signals loop exit",
    tools=[count_characters, exit_loop],
    output_key="review_feedback",
)