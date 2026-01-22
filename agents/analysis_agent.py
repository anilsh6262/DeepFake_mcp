class AnalysisAgent:
    def process(self, data):
        if data["label"] == "FAKE":
            data["risk_level"] = "HIGH"
        else:
            data["risk_level"] = "LOW"
        return data
