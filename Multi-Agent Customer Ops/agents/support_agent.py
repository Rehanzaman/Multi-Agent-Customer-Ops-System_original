from services.gemini import ask_gemini

class SupportAgent:

    def run(self, state):

        msg = state.messages[-1].content

        prompt = f"""
        You are a customer support AI.
        Solve the user's issue clearly and politely.

        User message: {msg}
        Context: {state.context}
        """

        result = ask_gemini(prompt)
        state.context["support_response"] = result

        return state