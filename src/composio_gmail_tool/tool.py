from crewai.tools import BaseTool


class ComposioGmailTool(BaseTool):
    name: str = "Use Composio for Gmail"
    description: str = "Lets you connect multiple Gmail accounts in Composio and give them as tools for your agents"

    def _run(self, argument: str) -> str:
        # Your tool's logic here
        return "Tool's result"
