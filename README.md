<p align="center"><img src="assets/logo.svg" width="128" alt="PlugSleuth logo"></p>
<h1 align="center">PlugSleuth</h1>
<p align="center">Find Claude plugins. Check what is inside. Then add them.</p>
<p align="center">
<img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-ffb703">
<img alt="Version 1.0.0" src="https://img.shields.io/badge/version-1.0.0-14213d">
<img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-2a9d8f">
</p>

## Why
Plugins can run commands and send data. PlugSleuth tells you what a plugin bundles before you add it.

- **Search** by name or need
- **Add** from a GitHub, GitLab or Bitbucket link
- **Check** for hooks, MCP servers and risky commands
- **Compare** plugins side by side
- Instructions only: no hooks or servers (the one script is a repo check for contributors)

## Install
**Claude web and desktop:** Customize > Plugins > Add > Add marketplace > `BoutrosGerges8/plugsleuth`

**Claude Code:**
```
/plugin marketplace add BoutrosGerges8/plugsleuth
/plugin install plugsleuth@plugsleuth
```
Turn on web search so it can search.

## Try it
- `find me a plugin for SEO`
- `is owner/repo safe to add?`
- `compare these two plugins: <link> <link>`
- `add this marketplace: https://github.com/owner/repo`

## Limits
It cannot install plugins for you. Its check is a review by an AI of the files it reads, not a security audit.

## Contributing
Ideas and fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Not affiliated with Anthropic. [MIT license](LICENSE).
