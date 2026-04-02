---
name: ida-pro
description: "Use IDA Pro MCP server for reverse engineering binary files. This skill guides through environment checks, launching IDA Pro, loading binaries, and using the full suite of MCP tools for static analysis, decompilation, patching, and debugging. Use when: (1) User needs to reverse engineer a binary executable, (2) Find passwords or hardcoded strings, (3) Analyze functions and control flow, (4) Patch instructions or modify binaries, (5) Use IDA Pro's decompiler and debugger via MCP automation. Requires IDA Pro 8.3+ (IDA Free not supported), Python 3.11+, and mcporter CLI."
---

# IDA Pro MCP Skill

## Overview

This skill enables AI agents to perform reverse engineering tasks using IDA Pro through the Model Context Protocol (MCP). It provides a complete workflow from environment verification to advanced binary analysis using the `ida-pro-mcp` server.

## Quick Start

1. **Check environment**: Verify IDA Pro, Python 3.11+, and mcporter are installed
2. **Install MCP server**: `pip install ida-pro-mcp` (or use virtual environment)
3. **Launch IDA Pro**: Open binary file manually or via `open_file` tool
4. **Start MCP plugin**: In IDA, go to **Edit → Plugins → MCP (Ctrl+Alt+M)**
5. **Connect with mcporter**: Configure `mcporter.json` and verify connection
6. **Begin analysis**: Use MCP tools like `decompile`, `list_funcs`, `int_convert`, etc.

## Environment Checks

Before starting, verify all prerequisites:

### Prerequisites Verification

```bash
# Check Python version (must be 3.11+)
python3 --version

# Check if mcporter is installed
which mcporter

# Check if IDA Pro is installed (look for common paths)
ls -la "/opt/ida/" 2>/dev/null || ls -la "C:\\Program Files\\IDA Pro" 2>/dev/null

# Check if ida-pro-mcp is installed
python3 -c "import ida_pro_mcp; print('ida-pro-mcp available')" 2>/dev/null || echo "Not installed"
```

### Installation Guide

If missing components:

```bash
# Install mcporter (Node.js)
npm install -g mcporter

# Install ida-pro-mcp in virtual environment
python3 -m venv venv
./venv/bin/pip install https://github.com/mrexodia/ida-pro-mcp/archive/refs/heads/main.zip

# Install IDA plugin (run from virtual environment)
./venv/bin/ida-pro-mcp --install
```

**Important**: After installing the IDA plugin, completely restart IDA Pro and your MCP client.

## IDA Pro Setup & File Loading

### Manual Loading
1. Launch IDA Pro
2. Open target binary file (`File → Open`)
3. Start MCP plugin (`Edit → Plugins → MCP` or `Ctrl+Alt+M`)
4. The plugin starts an HTTP server (default: `http://127.0.0.1:13337`)

### Automated Loading via MCP

Use the `open_file` tool to launch IDA with a binary:

```bash
mcporter call ida-pro-mcp.open_file file_path:/path/to/binary.exe switch:true
```

This creates a new IDA instance and automatically switches the MCP server to connect to it.

### Verifying Connection

```bash
# List available IDA instances
mcporter call ida-pro-mcp.list_instances

# Check server health
mcporter call ida-pro-mcp.server_health
```

## MCP Tool Categories

The `ida-pro-mcp` server provides dozens of tools organized by functionality:

### 1. Core Analysis Tools

**Function Discovery**
- `list_funcs(queries)`: List all functions (paginated)
- `lookup_funcs(queries)`: Get functions by address or name
- `analyze_funcs(addrs)`: Comprehensive function analysis

**Decompilation & Disassembly**
- `decompile(addr)`: Decompile function at address
- `disasm(addr)`: Disassemble function with full details
- `basic_blocks(addrs)`: Get basic blocks with CFG

**Cross-References**
- `xrefs_to(addrs)`: References to address(es)
- `xrefs_to_field(queries)`: References to struct fields
- `callees(addrs)`: Functions called by function(s)

### 2. Data Inspection Tools

**Memory Reading**
- `get_bytes(addrs)`: Read raw bytes
- `get_int(queries)`: Read integers (various types)
- `get_string(addrs)`: Read null-terminated strings
- `get_global_value(queries)`: Read global variables

**String & Pattern Search**
- `find_regex(queries)`: Search strings with regex
- `find_bytes(patterns, limit, offset)`: Find byte patterns
- `find_insns(sequences, limit, offset)`: Find instruction sequences
- `find(type, targets, limit, offset)`: Advanced search

### 3. Modification Operations

**Comments & Renaming**
- `set_comments(items)`: Set comments at addresses
- `rename(batch)`: Batch rename functions/globals/locals

**Code & Data Patches**
- `patch_asm(items)`: Patch assembly instructions
- `patch(patches)`: Patch multiple byte sequences
- `define_func(items)`: Define functions at addresses
- `undefine(items)`: Convert back to raw bytes

**Type Information**
- `declare_type(decls)`: Declare C types
- `set_type(edits)`: Apply types to functions/variables
- `infer_types(addrs)`: Infer types at addresses

### 4. Structure & Stack Analysis

**Structures**
- `read_struct(queries)`: Read structure field values
- `search_structs(filter)`: Search structures by name

**Stack Frames**
- `stack_frame(addrs)`: Get stack frame variables
- `declare_stack(items)`: Create stack variables
- `delete_stack(items)`: Delete stack variables

### 5. Advanced Operations

**Python Execution**
- `py_eval(code)`: Execute Python in IDA context (returns result/stdout/stderr)

**Export & Conversion**
- `export_funcs(addrs, format)`: Export functions (json/c_header/prototypes)
- `int_convert(inputs)`: Convert numbers between formats (decimal/hex/bytes/ASCII/binary)

**Graph & Call Analysis**
- `callgraph(roots, max_depth)`: Build call graph from root functions

### 6. Debugger Tools (Extension)

Enable debugger tools with `?ext=dbg` query parameter. Tools include:
- `dbg_start()`, `dbg_exit()`: Debugger control
- `dbg_bps()`, `dbg_add_bp(addrs)`: Breakpoint management
- `dbg_regs()`, `dbg_stacktrace()`: Register and stack inspection
- `dbg_read(regions)`, `dbg_write(regions)`: Memory access

## Common Reverse Engineering Workflows

### Password/String Recovery

1. List functions to find verification routines
2. Decompile suspicious functions
3. Search for hardcoded strings
4. Analyze comparison logic

Example workflow for password recovery:

```bash
# Find all functions
mcporter call ida-pro-mcp.list_funcs queries:""

# Look for verify/password/check functions
mcporter call ida-pro-mcp.list_funcs queries:"verify"

# Decompile function at address
mcporter call ida-pro-mcp.decompile addr:0x140001540

# Search for strings in binary
mcporter call ida-pro-mcp.find_regex queries:"password"
```

### Vulnerability Analysis

1. Identify entry points (main, exported functions)
2. Analyze input handling
3. Trace data flow through functions
4. Identify potential buffer overflows, integer overflows

### Malware Analysis

1. Examine imports (Windows APIs, network functions)
2. Analyze obfuscation techniques
3. Identify persistence mechanisms
4. Extract configuration data

## Examples

### Example 1: Find Hardcoded Password

```bash
# Decompile verifyPassword function
mcporter call ida-pro-mcp.decompile addr:0x140001540

# Output shows: return strcmp_0("MySecret123", input) == 0;
# Password found: MySecret123
```

### Example 2: Analyze Function Dependencies

```bash
# Get call graph from main function
mcporter call ida-pro-mcp.callgraph roots:0x14000156f max_depth:3

# List functions called by main
mcporter call ida-pro-mcp.callees addrs:0x14000156f
```

### Example 3: Patch Instruction (NOP)

```bash
# Patch instruction at 0x140001569 to NOPs
mcporter call ida-pro-mcp.patch_asm items:'[{"addr": "0x140001569", "asm": "nop"}]'
```

## Troubleshooting

### Common Issues

1. **"Connection refused" error**: IDA MCP plugin not running. Start via `Edit → Plugins → MCP`.
2. **"No IDA instances discovered"**: No binary loaded in IDA. Open a file first.
3. **Tool returns empty results**: Check if address is valid (within loaded binary range).
4. **Python version mismatch**: IDA Pro may use different Python. Use `idapyswitch` to switch.

### Debug Commands

```bash
# Check MCP server status
mcporter list ida-pro-mcp --schema

# Test basic connectivity
mcporter call ida-pro-mcp.server_health

# List all available tools
mcporter list ida-pro-mcp --schema | grep "function " | wc -l
```

## Best Practices

1. **Always check `server_health`** before starting analysis
2. **Use virtual environments** for Python dependencies
3. **Save IDB frequently** - MCP modifications are applied to live IDB
4. **Combine tools strategically** - Use `list_funcs` → `decompile` → `xrefs_to` workflow
5. **Leverage batch operations** - Many tools accept arrays for efficient processing

## Skill Resources

This skill includes bundled resources to assist with environment verification and tool reference:

### `references/tools.md`
Complete reference of all MCP tools available through `ida-pro-mcp`, organized by category with parameter details. Load this file when you need to:
- Look up specific tool signatures and parameters
- Discover available analysis capabilities
- Understand tool categories and purposes

### `scripts/check_environment.py`
Python script to verify all prerequisites and installation status. Run this script when:
- Setting up a new environment for IDA Pro MCP
- Troubleshooting connectivity issues
- Verifying installation completeness

Usage:
```bash
python3 scripts/check_environment.py
```

## References

For complete tool documentation and examples, see:
- [ida-pro-mcp GitHub](https://github.com/mrexodia/ida-pro-mcp)
- [MCP Protocol](https://modelcontextprotocol.io)
- [IDA Pro Documentation](https://hex-rays.com/ida-pro/)

---

**Note**: This skill assumes IDA Pro 8.3+ is legally licensed. IDA Free is not supported by the MCP server.
