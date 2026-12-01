import os
import asyncio
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

# Load environment variables
load_dotenv()


async def main():

    # Validate API key
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OpenAI API key is missing.")

    # Configure OpenAI model
    model_client = OpenAIChatCompletionClient(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    )

    try:
        # Create HR Assistant Agent
        agent = AssistantAgent(
            name="hr_assistant",
            model_client=model_client,
            system_message="You are an HR assistant."
        )

        # Enhanced task prompt
        task = """
        Act as an experienced technical recruiter.

        Create a professional job description for a
        Junior Python Developer with 0-2 years of experience.

        Cover the following areas:
        - Core job responsibilities.
        - Python programming and technical skills.
        - Debugging, testing and problem-solving.
        - Team collaboration and communication.
        - Learning and professional development.

        Guidelines:
        - Use professional, simple and inclusive language.
        - Keep expectations suitable for junior candidates.
        - Generate exactly five bullet points.
        - Each bullet must contain one concise sentence.
        - Avoid unnecessary qualifications and explanations.

        Follow this exact output format:

        Job Title: Junior Python Developer
        Experience: 0-2 years

        Job Description:
        - First point
        - Second point
        - Third point
        - Fourth point
        - Fifth point

        Do not use numbered lists or additional sections.
        """

        # Execute agent and display response
        await Console(agent.run_stream(task=task))

    except Exception as error:
        print(f"Execution failed: {error}")

    finally:
        # Close model client
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())