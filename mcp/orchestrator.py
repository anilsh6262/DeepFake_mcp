from model.predictor import DeepFakePredictor
from agents.analysis_agent import AnalysisAgent
from agents.decision_agent import DecisionAgent
from agents.explanation_agent import ExplanationAgent
from agents.audit_agent import AuditAgent

class MCPOrchestrator:
    def __init__(self):
        self.predictor = DeepFakePredictor()
        self.analysis_agent = AnalysisAgent()
        self.decision_agent = DecisionAgent()
        self.explanation_agent = ExplanationAgent()
        self.audit_agent = AuditAgent()

    def run(self, file_path):
        prediction = self.predictor.predict(file_path)
        analysis = self.analysis_agent.process(prediction)
        decision = self.decision_agent.process(analysis)
        explanation = self.explanation_agent.process(decision)
        audit = self.audit_agent.process(explanation)

        return audit
