from connection import config
from pydantic import BaseModel
from agents import Agent , Runner , RunContextWrapper , trace
import asyncio

class TravelPlanningAssistant(BaseModel):
    name : str
    trip_type : str
    travel_profile : str

user_01 = TravelPlanningAssistant(name="Zoha" , trip_type="Adventure" , travel_profile="Family")


def dynamic_instuctions(ctx:RunContextWrapper[TravelPlanningAssistant] , agent : Agent):
    if(ctx.context.trip_type == "Adventure" and ctx.context.travel_profile == "Solo" ):
        return "Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people."
    elif(ctx.context.trip_type == "Cultural" and ctx.context.travel_profile == "Family" ):
        return "Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations."
    elif(ctx.context.trip_type == "Business" and ctx.context.travel_profile == "Executive" ):
        return "Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges."
    

agent = Agent(
    name = "Travel Planning Assistant Agent",
    instructions=dynamic_instuctions,
)

async def main():
    with trace("Travel Planning Assistant"):
        result = await Runner.run(starting_agent= agent , input="I’m thinking of visiting Italy. What should I see and where should I stay?" , run_config=config , context=user_01)
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
