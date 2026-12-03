# Design tokens

The browser loads [tokens.css](../field_inspection_sync/static/tokens.css) before the page styles. Its shared palette is pinned to source revision a13378c and token blob 41d6d6d. Confirm the blob and review the new contrast when adopting a token update.

| Purpose | Tokens |
| --- | --- |
| Page and sections | `--bg`, `--surface` |
| Text and secondary text | `--fg`, `--muted` |
| Primary action or selection | `--primary`, `--on-primary` |
| Focus and input borders | `--focus`, `--control-border` |
| Errors | `--danger`, `--danger-bg` |

The current item has a text or semantic state as well as color. Reuse tokens for drawn views and test focus in both themes. Render body text with the local system font.
