"""MCP connector template (ArkOne 'MCP first' doctrine).
Every feature ships as an MCP tool: clear name, typed inputs, error messages
a model can recover from, sandboxed permissions, and a token budget per run.
No real MCP SDK needed for the demo — this is the shape of the connector.
"""
TOOLS = {
    "get_invoice": {"description": "Fetch an invoice total for a month. Read-only.",
                    "permissions": ["billing:read"], "inputs": {"month": "str"}},
    "reset_password": {"description": "Send a password reset link. No secret access.",
                       "permissions": ["auth:reset"], "inputs": {"user": "str"}},
}
TOKEN_BUDGET_PER_RUN = 1000

class Connector:
    """Scoped tool calls with a per-run token budget and no secret access."""
    def __init__(self, budget=TOKEN_BUDGET_PER_RUN):
        self.budget, self.spent = budget, 0
    def call(self, tool, **kwargs):
        if tool not in TOOLS:
            return {"error": f"unknown tool {tool!r}; available: {sorted(TOOLS)}"}
        cost = 50 + 10 * len(str(kwargs))
        if self.spent + cost > self.budget:
            return {"error": "token budget exceeded; split the run or raise the budget"}
        self.spent += cost
        if tool == "get_invoice":
            return {"tool": tool, "answer": f"Invoice total for {kwargs.get('month')} is $1,240.00"}
        return {"tool": tool, "answer": f"Password reset link sent to {kwargs.get('user')}"}

if __name__ == "__main__":
    c = Connector()
    print(c.call("get_invoice", month="November"))
    print(c.call("delete_all_customers"))
    print("tokens spent:", c.spent, "/", c.budget)
