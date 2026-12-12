"""MCP tool: get_project_status.

Contract: Return the current project status snapshot, including simulated day,
margin, review rounds used, questions asked, and analyses run.

Cost: free (no charge).
Sim-time advancement: none.
"""
# Copyright (c) 2026 Matheus Couto

from subsea_bench.models import ProjectStatus


async def get_project_status() -> ProjectStatus:
    """MCP tool handler: return the current ProjectStatus."""
    raise NotImplementedError
