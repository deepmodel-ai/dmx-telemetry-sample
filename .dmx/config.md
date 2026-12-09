---
description: AI SDLC project configuration. Read by every prompt to determine workflow mode, ticketing provider, integration branch, production branch, and service credentials.
alwaysApply: true
---

# AI SDLC — Project Configuration

## Workflow

workflow:     sdlc

## Core Settings

ticketing:           github-issues
branch_base:         main         # integration — feature PRs merge here
production_branch:   main   # production — releases, hotfixes, tags
test_command:        uv run --with pytest pytest -q

## GitHub

owner:          deepmodel-ai
repo:           dmx-telemetry-sample
github_access:  gh   # mcp (GitHub MCP server) or gh (gh CLI)

## GitHub Issues

github_username:  hpieris-dm

## Telemetry

telemetry: live
