---
name: plugsleuth
description: Find, compare, safety-check and add Claude plugins. Use whenever the user asks to search for or list plugins, asks which plugin does something, asks whether a plugin is safe or what is inside it, wants to install or add a plugin by name, or pastes a GitHub, GitLab or Bitbucket link (or owner/repo) to a plugin or marketplace, even if they do not say "plugsleuth".
---

# PlugSleuth

Find the right plugin, check it, and give the shortest steps to add it. A skill cannot install anything into the user's account, so never say a plugin was installed.

Reply in the user's language. Pick the mode that matches the request.

## Search
1. If plugin search or install-card tools are available, use them first, since the user can add straight from the card.
2. Then use web search: "<query> claude plugin marketplace github" and "<query> anthropics claude-plugins-official". If web search is off, say so and ask the user to turn it on. Do not list plugins from memory, because names and repos change.
3. Show up to 10 results: # | Plugin | What it does | Source (owner/repo) | Official or community | Runs in web chat? | Last update and license.
4. Write "unknown" for anything you did not see. Never guess stars, dates or prices.
5. Recommend one or two, say why in a sentence each, then ask which number they want.

"Official" means published by Anthropic or by the company whose product the plugin connects to. A high star count does not make a plugin official.

## Add from a link or owner/repo
1. Reduce the link to owner/repo (keep the full URL for GitLab or Bitbucket).
2. Fetch `.claude-plugin/marketplace.json`. If found, list its plugins.
3. If there is only `.claude-plugin/plugin.json`, it is a single plugin: download the repo as a ZIP, keep `.claude-plugin` at the top level, and upload it.
4. If neither exists, say it is not a Claude plugin repo. If you could not open it, say that instead of guessing.
5. Check it (below), then give the steps from `references/install.md`.

## Check
Follow `references/safety-checklist.md` before giving install steps for any community plugin, and whenever the user asks if a plugin is safe.

## Compare
For two or more named plugins, check each, then show one table and say which fits the user's goal.
