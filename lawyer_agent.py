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
        # Create Lawyer Assistant Agent
        agent = AssistantAgent(
            name="lawyer_assistant",
            model_client=model_client,
            system_message="You are a lawyer."
        )

        # Define the legal job description task
        task = """
        Create a professional job description for a
        Junior Lawyer with 0-2 years of experience.

        Cover the following areas:
        - Legal research and case analysis.
        - Drafting legal documents and contracts.
        - Legal compliance and confidentiality.
        - Client communication and case management.
        - Professional ethics and continuous learning.

        Guidelines:
        - Use professional, clear and inclusive language.
        - Keep expectations suitable for junior lawyers.
        - Include relevant educational qualifications.
        - Generate exactly five bullet points.
        - Each bullet must contain one concise sentence.
        - Avoid unnecessary explanations.

        Follow this exact output format:

        Job Title: Junior Lawyer
        Experience: 0-2 years
        Qualification: Relevant law degree

        Job Description:
        - First point
        - Second point
        - Third point
        - Fourth point
        - Fifth point

        Do not include additional sections.
        """

        # Execute agent and display response
        await Console(agent.run_stream(task=task))

    except Exception as error:
        print(f"Execution failed: {error}")

    finally:
        # Release model client resources
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())