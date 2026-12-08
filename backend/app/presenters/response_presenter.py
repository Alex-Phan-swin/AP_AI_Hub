class ResponsePresenter:

    def format(
        self,
        run_id: int,
        domain: str,
        tool: str,
        result: dict
    ):

        return {
            "run_id": run_id,
            "domain": domain,
            "tool": tool,
            "status": "completed",
            "result": result
        }