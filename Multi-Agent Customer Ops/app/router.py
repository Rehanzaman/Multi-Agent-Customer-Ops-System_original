from agents.context_agent import ContextAgent
from agents.support_agent import SupportAgent
from agents.sales_agent import SalesAgent
from agents.supervisor_agent import SupervisorAgent

from fastapi import APIRouter

router = APIRouter()

@router.get("/test")
def test():
    return {"msg": "Router working"}

class Router:

    def __init__(self):
        self.context = ContextAgent()
        self.support = SupportAgent()
        self.sales = SalesAgent()
        self.supervisor = SupervisorAgent()

    def route(self, state):

        msg = state.messages[-1].content.lower()

        # STEP 1: Always load context
        state = self.context.run(state)

        # STEP 2: Dynamic agent selection (NO FIXED PIPELINE)
        active_agents = []

        if any(word in msg for word in ["problem", "issue", "help", "error"]):
            active_agents.append(self.support)

        if any(word in msg for word in ["buy", "price", "order", "product"]):
            active_agents.append(self.sales)

        # STEP 3: Run selected agents dynamically
        for agent in active_agents:
            state = agent.run(state)

        # STEP 4: Supervisor always runs
        state = self.supervisor.run(state)

        return state