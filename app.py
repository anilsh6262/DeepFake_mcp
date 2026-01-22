from mcp.orchestrator import MCPOrchestrator

def main():
    print("=== DeepFake Detection using MCP & AI Agents ===\n")

    orchestrator = MCPOrchestrator()
    result = orchestrator.run("uploads/sample_video.mp4")

    print("\n=== FINAL RESULT ===")
    for key, value in result.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
