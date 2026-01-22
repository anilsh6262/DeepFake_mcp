class ExplanationAgent:
    def process(self, data):
        data["explanation"] = (
            f"The content is classified as {data['label']} "
            f"with confidence {data['confidence']} "
            f"and risk level {data['risk_level']}."
        )
        return data
