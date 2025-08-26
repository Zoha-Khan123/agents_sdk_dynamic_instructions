from connection import config
from pydantic import BaseModel
from agents import Agent , Runner , RunContextWrapper , function_tool
import asyncio

class Person(BaseModel):
    name : str
    age : int

person_01 = Person(name="Zoha",age=20)

@function_tool
def user_info(ctx:RunContextWrapper[Person]):
    """ when a user ask about a personal information you call this tool """
    return ctx.context.age

agent = Agent(
    name = "Assistant Agent",
    instructions="You are a helpful assistant , when a user ask about a personal information you must call the tool",
    tools = [user_info]
)


async def main():
    result = await Runner.run(starting_agent= agent , input="What is the age" , run_config=config , context=person_01)
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
