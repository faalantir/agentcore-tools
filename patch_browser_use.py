#!/usr/bin/env python3
"""
Patch Browser Use to work with AWS Bedrock AgentCore Browser Tool.
This script modifies the browser_use package to support CDP headers.
"""

import os
import sys
import shutil
from pathlib import Path

def find_browser_use_session():
    """Find the browser_use/browser/session.py file."""
    try:
        import browser_use
        package_path = Path(browser_use.__file__).parent
        session_file = package_path / "browser" / "session.py"
        return session_file
    except ImportError:
        print("❌ browser-use package not found. Please install it first:")
        print("   pip install browser-use")
        sys.exit(1)

def patch_session_file(session_file):
    """Apply patches to session.py."""
    print(f"📝 Patching {session_file}...")
    
    # Backup original file
    backup_file = session_file.with_suffix('.py.backup')
    if not backup_file.exists():
        shutil.copy(session_file, backup_file)
        print(f"✅ Backup created: {backup_file}")
    
    # Read current content
    with open(session_file, 'r') as f:
        content = f.read()
    
    # Patch 1: Add headers to profile_kwargs
    old_code_1 = """if not cdp_url:
\t\t\tprofile_kwargs['is_local'] = True"""
    
    new_code_1 = """if not cdp_url:
\t\t\tprofile_kwargs['is_local'] = True
\t\tif headers:
\t\t\tprofile_kwargs['headers'] = headers"""
    
    if old_code_1 in content:
        content = content.replace(old_code_1, new_code_1)
        print("✅ Patch 1 applied: Added headers to profile_kwargs")
    else:
        print("⚠️  Patch 1 already applied or code structure changed")
    
    # Patch 2: Add headers to CDPClient initialization
    old_code_2 = "self._cdp_client_root = CDPClient(self.cdp_url)"
    new_code_2 = "self._cdp_client_root = CDPClient(self.cdp_url, additional_headers=self.browser_profile.headers)"
    
    if old_code_2 in content:
        content = content.replace(old_code_2, new_code_2)
        print("✅ Patch 2 applied: Added headers to CDPClient")
    else:
        print("⚠️  Patch 2 already applied or code structure changed")
    
    # Write patched content
    with open(session_file, 'w') as f:
        f.write(content)
    
    print(f"✅ Patching complete!")
    print(f"💡 Original file backed up to: {backup_file}")

def main():
    print("=" * 80)
    print("🔧 Browser Use Patcher for AWS Bedrock AgentCore")
    print("=" * 80)
    
    session_file = find_browser_use_session()
    
    if not session_file.exists():
        print(f"❌ Session file not found: {session_file}")
        sys.exit(1)
    
    print(f"📍 Found session file: {session_file}")
    
    patch_session_file(session_file)
    
    print("=" * 80)
    print("✅ Browser Use is now ready to work with AgentCore Browser Tool!")
    print("=" * 80)

if __name__ == "__main__":
    main()
