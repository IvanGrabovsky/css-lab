import os
import re

# Standard replacements for variable references in CSS rules
var_map = {
    'var(--bg)': 'var(--bg-color)',
    'var(--card)': 'var(--surface-color)',
    'var(--surface)': 'var(--surface-color)',
    'var(--text)': 'var(--text-main)',
    'var(--text-primary)': 'var(--text-main)',
    'var(--text-secondary)': 'var(--text-muted)',
    'var(--muted)': 'var(--text-muted)',
    'var(--border)': 'var(--border-color)',
    'var(--radius)': 'var(--radius-lg)',
    'var(--space)': 'var(--radius-lg)', # Used in 02
    'var(--ok)': 'var(--success)',
    
    # Prefix specifics
    'var(--ds-bg)': 'var(--bg-color)',
    'var(--ds-surface)': 'var(--surface-color)',
    'var(--ds-text)': 'var(--text-main)',
    'var(--ds-text-muted)': 'var(--text-muted)',
    'var(--ds-primary)': 'var(--primary)',
    'var(--ds-secondary)': 'var(--accent)',
    'var(--ds-radius)': 'var(--radius-lg)',
    
    # Palette specifics
    'var(--palette-bg)': 'var(--bg-color)',
    'var(--palette-border)': 'var(--border-color)',
    'var(--palette-text)': 'var(--text-main)',
    'var(--palette-muted)': 'var(--text-muted)',
    'var(--palette-accent)': 'var(--primary)',
    
    # Modal specifics
    'var(--modal-bg)': 'var(--surface-color)',
    'var(--modal-border)': 'var(--border-color)',
    'var(--modal-text)': 'var(--text-main)',
    'var(--modal-text-muted)': 'var(--text-muted)',
}

def process_file(filepath, is_light_theme=False):
    with open(filepath, 'r') as f:
        content = f.read()

    # Step 1: Replace variable usages
    for old, new in var_map.items():
        content = content.replace(old, new)
        
    # Step 2: Handle :root block
    # We will use regex to find the :root block and then selectively replace it
    root_pattern = re.compile(r':root\s*\{[^}]*\}', re.MULTILINE)
    
    if is_light_theme:
        # For light themes, we replace the whole root block with just the light overrides
        light_overrides = """:root {
  --bg-color: #f8fafc;
  --text-main: #0f172a;
  --text-muted: #64748b;
  --border-color: #e2e8f0;
  --surface-color: #ffffff;
}"""
        content = root_pattern.sub(light_overrides, content)
    else:
        # For dark themes, we can just remove the duplicate variables. 
        # But wait, some have specific variables (like --btn-cancel in modal).
        # It's easier to just strip the common ones and keep the rest.
        
        def replace_root(match):
            root_content = match.group(0)
            # Remove lines that define standard variables that we moved to shared
            lines = root_content.split('\n')
            new_lines = []
            vars_to_remove = [
                '--bg:', '--bg-color:', '--card:', '--surface:', '--text:', '--muted:', '--text-muted:', 
                '--border:', '--radius:', '--space:', '--ok:', '--danger:', '--primary:', '--text-primary:',
                '--text-secondary:', '--surface-bg:', '--surface-border:', '--font-sans:', '--ds-bg:',
                '--ds-surface:', '--ds-text:', '--ds-text-muted:', '--ds-primary:', '--ds-secondary:',
                '--ds-radius:', '--palette-bg:', '--palette-border:', '--palette-text:', '--palette-muted:',
                '--palette-accent:', '--modal-bg:', '--modal-border:', '--modal-text:', '--modal-text-muted:'
            ]
            for line in lines:
                should_remove = False
                for v in vars_to_remove:
                    if v in line:
                        should_remove = True
                        break
                if not should_remove:
                    new_lines.append(line)
                    
            # If the block is effectively empty (just :root { }), return empty string
            if len([l for l in new_lines if l.strip() not in (':root {', '}')]) == 0:
                return ''
                
            return '\n'.join(new_lines)
            
        content = root_pattern.sub(replace_root, content)

    with open(filepath, 'w') as f:
        f.write(content)

base_dir = '/Users/grabovsky/projects/css-lab'

# Light themes
light_modules = ['06-view-transitions', '13-floating-action-menu', '14-dashboard-widgets']

import glob
for filepath in glob.glob(os.path.join(base_dir, '*/style.css')):
    module_name = os.path.basename(os.path.dirname(filepath))
    print(f"Processing {module_name}...")
    is_light = module_name in light_modules
    process_file(filepath, is_light)
