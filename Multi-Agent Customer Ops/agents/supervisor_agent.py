from services.gemini import ask_gemini

class SupervisorAgent:

    def run(self, state):

        support = state.context.get("support_response", "")
        sales = state.context.get("sales_response", "")

        prompt = f"""
        You are a supervisor AI.

        You must validate and combine responses.

        Support Answer:
        {support}

        Sales Answer:
        {sales}

        Rules:
        - Remove contradictions
        - Choose best answer
        - Keep response short and useful

        Final Response:
        """

        final = ask_gemini(prompt)

        state.final_response = final
        return state