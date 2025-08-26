from connection import config
from pydantic import BaseModel
from agents import Agent , Runner , RunContextWrapper , trace
import asyncio

class MedicalConsultation(BaseModel):
    name : str
    user_level : str

user_01 = MedicalConsultation(name="Zoha",user_level="Doctor")


def dynamic_instuctions(ctx:RunContextWrapper[MedicalConsultation] , agent : Agent):
    if(ctx.context.user_level == "Patient"):
        return "Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring."
    elif(ctx.context.user_level == "Medical Student"):
        return "Use moderate medical terminology with explanations. Include learning opportunities"
    elif(ctx.context.user_level == "Doctor"):
        return "Use full medical terminology, abbreviations, and clinical language. Be concise and professional."
    

agent = Agent(
    name = "Assistant Agent",
    instructions=dynamic_instuctions,
)

async def main():
    with trace("Learn Dynamic Instructions"):
        result = await Runner.run(starting_agent= agent , input="I have a headache since yesterday. What should I do?" , run_config=config , context=user_01)
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
