import crewai, inspect
print('crewai module:', crewai)
for name in dir(crewai):
    if 'tool' in name.lower():
        print(name)
try:
    import crewai.tools as ct
    print('crewai.tools members:', [n for n in dir(ct) if not n.startswith('_')][:200])
    # Search submodules for StructuredTool
    for sub in ['agent_tools', 'tool_calling', 'cache_tools', 'tool_usage']:
        try:
            m = getattr(ct, sub)
            for name in dir(m):
                if 'structured' in name.lower() or 'structuredtool' in name.lower() or 'StructuredTool' in name:
                    print('Found candidate in', sub, name)
            if hasattr(m, 'StructuredTool'):
                print('Found StructuredTool in', sub)
                try:
                    print('StructuredTool._run signature:', inspect.signature(m.StructuredTool._run))
                except Exception as e:
                    print('Could not inspect signature:', e)
        except Exception as e:
            print('could not import submodule', sub, e)
except Exception as e:
    print('error inspecting crewai.tools:', e)
