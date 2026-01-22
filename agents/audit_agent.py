import datetime

class AuditAgent:
    def process(self, data):
        data["audit_time"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return data
