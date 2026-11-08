# Claude runtime and cross-surface limitations

- This is a **skill-only plugin**, not an MCP server. It installs the prompt workflow and data files in Claude.
- Claude Chat can interpret uploaded portraits with vision, but cannot be assumed to execute bundled `.py` files. Ask for physical measurements whenever needed for absolute centimeters.
- Claude Cowork and Claude Code may have a local shell/filesystem. Use the portable bundled scripts where actually available. They do not detect face landmarks from image pixels and should never be presented as doing so.
- Image-generation capability is **optional and tool-dependent**, not provided by this plugin. If the runtime has no image-editing/generation action, provide the tested `image_brief.py` prompt; never silently contact a third-party service or suggest a nonexistent native image tool.
- Only use user-supplied photos and do not store or upload them beyond what the user requested. The platform's own retention and processing policies still apply.
- If a tool fails, never manufacture scores, files, or rendered images. Report which stage could not be completed.
