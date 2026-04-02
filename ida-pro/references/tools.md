# IDA Pro MCP Tools Reference

Complete list of tools available through the `ida-pro-mcp` server, organized by category.

## Core Management Tools

### `server_health()`
Health/ready probe for MCP server and current IDB state.

### `server_warmup(wait_auto_analysis?, build_caches?, init_hexrays?)`
Warm up IDA subsystems to reduce first-call latency.

### `list_instances()`
List discovered IDA Pro instances and indicate which one is active.

### `select_instance(port, host?)`
Switch this MCP server to proxy requests to a different IDA Pro instance.

### `open_file(file_path, switch?, autonomous?, new_database?, timeout?)`
Open a file in a new IDA Pro instance.

## Function Analysis

### `lookup_funcs(queries)`
Get function(s) by address or name (auto-detects, accepts list or comma-separated string).

### `list_funcs(queries)`
List functions (paginated, filtered).

### `analyze_funcs(addrs)`
Comprehensive function analysis (decompilation, assembly, xrefs, callees, callers, strings, constants, basic blocks).

### `callees(addrs)`
Get functions called by function(s) at address(es).

## Decompilation & Disassembly

### `decompile(addr)`
Decompile function at the given address.

### `disasm(addr)`
Disassemble function with full details (arguments, stack frame, etc).

### `basic_blocks(addrs)`
Get basic blocks with successors and predecessors.

## Cross-References

### `xrefs_to(addrs)`
Get all cross-references to address(es).

### `xrefs_to_field(queries)`
Get cross-references to specific struct field(s).

## Memory Reading

### `get_bytes(addrs)`
Read raw bytes at address(es).

### `get_int(queries)`
Read integer values using ty (i8/u64/i16le/i16be/etc).

### `get_string(addrs)`
Read null-terminated string(s).

### `get_global_value(queries)`
Read global variable value(s) by address or name (auto-detects, compile-time values).

## Search Operations

### `find_regex(queries)`
Search strings with case-insensitive regex (paginated).

### `find_bytes(patterns, limit=1000, offset=0)`
Find byte pattern(s) in binary (e.g., "48 8B ?? ??"). Max limit: 10000.

### `find_insns(sequences, limit=1000, offset=0)`
Find instruction sequence(s) in code. Max limit: 10000.

### `find(type, targets, limit=1000, offset=0)`
Advanced search (immediate values, strings, data/code references). Max limit: 10000.

## Modification Operations

### `set_comments(items)`
Set comments at address(es) in both disassembly and decompiler views.

### `rename(batch)`
Unified batch rename operation for functions, globals, locals, and stack variables.

### `patch_asm(items)`
Patch assembly instructions at address(es).

### `patch(patches)`
Patch multiple byte sequences at once.

### `define_func(items)`
Define function(s) at address(es). Optionally specify `end` for explicit bounds.

### `define_code(items)`
Convert bytes to code instruction(s) at address(es).

### `undefine(items)`
Undefine item(s) at address(es), converting back to raw bytes.

## Type Operations

### `declare_type(decls)`
Declare C type(s) in the local type library.

### `set_type(edits)`
Apply type(s) to functions, globals, locals, or stack variables.

### `infer_types(addrs)`
Infer types at address(es) using Hex-Rays or heuristics.

## Structure Operations

### `read_struct(queries)`
Read structure field values at specific address(es).

### `search_structs(filter)`
Search structures by name pattern.

## Stack Frame Operations

### `stack_frame(addrs)`
Get stack frame variables for function(s).

### `declare_stack(items)`
Create stack variable(s) at specified offset(s).

### `delete_stack(items)`
Delete stack variable(s) by name.

## Import/Export Operations

### `imports(offset, count)`
List all imported symbols with module names (paginated).

### `export_funcs(addrs, format)`
Export function(s) in specified format (json, c_header, or prototypes).

## Conversion Utilities

### `int_convert(inputs)`
Convert numbers to different formats (decimal, hex, bytes, ASCII, binary).

## Graph Analysis

### `callgraph(roots, max_depth)`
Build call graph from root function(s) with configurable depth.

## Python Execution

### `py_eval(code)`
Execute arbitrary Python code in IDA context (returns dict with result/stdout/stderr, supports Jupyter-style evaluation).

## Debugger Tools (Requires `?ext=dbg`)

### Control
- `dbg_start()`: Start debugger process
- `dbg_exit()`: Exit debugger process
- `dbg_continue()`: Continue execution
- `dbg_run_to(addr)`: Run to address
- `dbg_step_into()`: Step into instruction
- `dbg_step_over()`: Step over instruction

### Breakpoints
- `dbg_bps()`: List all breakpoints
- `dbg_add_bp(addrs)`: Add breakpoint(s)
- `dbg_delete_bp(addrs)`: Delete breakpoint(s)
- `dbg_toggle_bp(items)`: Enable/disable breakpoint(s)

### Registers
- `dbg_regs()`: All registers, current thread
- `dbg_regs_all()`: All registers, all threads
- `dbg_regs_remote(tids)`: All registers, specific thread(s)
- `dbg_gpregs()`: GP registers, current thread
- `dbg_gpregs_remote(tids)`: GP registers, specific thread(s)
- `dbg_regs_named(names)`: Named registers, current thread
- `dbg_regs_named_remote(tid, names)`: Named registers, specific thread

### Stack & Memory
- `dbg_stacktrace()`: Call stack with module/symbol info
- `dbg_read(regions)`: Read memory from debugged process
- `dbg_write(regions)`: Write memory to debugged process

## Batch Operations

Many tools support batch processing by accepting arrays of inputs. Batch operations return `[{..., error: null|string}, ...]` for each item.

## Pagination

Search functions use cursor-based pagination with `limit` (default: 1000, max: 10000) and return `cursor: {next: offset}` or `{done: true}`.

## Error Handling

All tools return structured errors with `-32000` code for IDA connectivity issues. Always check `server_health()` before starting analysis.