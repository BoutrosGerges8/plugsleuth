# Install steps

Menus change. If the user says a button is missing, search Anthropic's help pages.

Claude web and desktop:
1. Open claude.ai/plugins (or Customize > Plugins).
2. Add > Add marketplace > Add from a repository.
3. Paste owner/repo, then press Add on the plugin.

Claude Code:

    /plugin marketplace add owner/repo
    /plugin install plugin-name@marketplace-name

`marketplace-name` is the `name` field in `marketplace.json`, not the repo name.
