class DecisionAgent:
    def process(self, data):
        if data["risk_level"] == "HIGH":
            data["decision"] = "REJECTED"
        else:
            data["decision"] = "ACCEPTED"
        return data
