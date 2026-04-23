from services.gemini import ask_gemini

class SalesAgent:

    def run(self, state):

        msg = state.messages[-1].content

        prompt = f"""
        You are a sales AI agent.
        Detect buying intent and suggest products.

        User message: {msg}
        """

        result = ask_gemini(prompt)
        state.context["sales_response"] = result

        return state