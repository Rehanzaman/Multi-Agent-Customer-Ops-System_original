from core.memory import Memory

memory = Memory()

class ContextAgent:

    def run(self, state):

        history = memory.get(state.user_id)

        state.context["history"] = history
        state.context["info"] = "User context loaded"

        return state