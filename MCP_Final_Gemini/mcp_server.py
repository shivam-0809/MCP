import pandas as pd
from modelcontextprotocol import MCPServer, MCPTool

class CSVTestDataTool(MCPTool):
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)
        super().__init__(name="csv_test_data", description="Fetch and test CSV data")

    async def fetch_test_case(self, test_id: str) -> str:
        row = self.df[self.df['id'] == int(test_id)]
        if row.empty:
            return "Test case not found"
        data = row.iloc[0]
        return f"Input: {data['input_data']}, Expected: {data['expected_output']}"

async def main():
    server = MCPServer(name="MCP CSV Test Server")
    csv_tool = CSVTestDataTool("testdata.csv")
    server.add_tool(csv_tool)
    print("MCP CSV Test Server started, listening for requests...")
    await server.run()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
