---
name: Windows Terminal
slug: windows-terminal
rank: 74
website: https://learn.microsoft.com/windows/terminal
description: Microsoft's modern terminal for Windows with tabs, panes, GPU text rendering, and profiles for PowerShell, WSL, and CMD.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: microsoft/terminal
logo: https://github.com/microsoft.png?size=96
docs_url: https://learn.microsoft.com/windows/terminal
categories: [terminals]

tags: [terminal, windows, powershell, wsl, microsoft]
platforms: [windows]
company: Microsoft
languages: [cpp]
language: cpp
features:
  - Tabs and split panes
  - Profiles for PowerShell, Command Prompt, WSL distros, and SSH
  - GPU-accelerated text rendering and ligatures
  - JSON settings and themes
  - Default terminal in recent versions of Windows 11
install: |
  winget install Microsoft.WindowsTerminal
---

Windows Terminal turned the Windows command line from an embarrassment into a pleasure. It hosts PowerShell, Command Prompt, and Linux shells through WSL in tabs and panes, renders text with the GPU, and supports themes and custom keybindings through a JSON settings file.

It is open source under MIT and the default terminal in Windows 11, so you have likely already got it. The project also gave the world a rebuilt console host and the Cascadia Code font.

For developers on Windows, a typical setup is Windows Terminal running a WSL Ubuntu shell with Starship and your usual Linux tools. It is not available on other platforms, where iTerm2 or Ghostty fill that role.
