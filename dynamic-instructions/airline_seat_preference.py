from connection import config
from pydantic import BaseModel
from agents import Agent , Runner , RunContextWrapper , trace
import asyncio

class Airline_Seat_Preference(BaseModel):
    name : str
    seat_preference : str
    travel_experience : str

user_01 = Airline_Seat_Preference(name="Zoha",seat_preference="Premium",travel_experience="Middle")


def dynamic_instuctions(ctx:RunContextWrapper[Airline_Seat_Preference] , agent : Agent):
    """ when a user ask about travelling by plane you must call this tool and give suggestions according to this conditions"""
    if(ctx.context.seat_preference == "Window" and ctx.context.travel_experience == "First-time"):
        return "Explain window benefits, mention scenic views, reassure about flight experience"
    elif(ctx.context.seat_preference == "Middle" and ctx.context.travel_experience == "Frequent"):
        return "Acknowledge the compromise, suggest strategies, offer alternatives"
    else:
        return "Highlight luxury options, upgrades, priority boarding"
    

agent = Agent(
    name = "Airline Seat Preference Agent",
    instructions=dynamic_instuctions,
)

async def main():
    with trace("Exercise-02 Airline Seat Preference"):
        result = await Runner.run(starting_agent= agent , input="I travel England suggest me about travelling plane" , run_config=config , context=user_01)
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
