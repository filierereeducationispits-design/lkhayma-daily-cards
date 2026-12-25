# Security policy

Only the latest version on `main` receives fixes.

## Reporting a vulnerability

Please do not post the details in a public issue. Use **Security → Report a vulnerability**
on the repository page. If that button is not there, open an issue that only asks for a
private contact, without details.

> **To be completed by the maintainer:** enable *private vulnerability reporting* in
> Settings → Security, or add a contact address here.

## What the tool does with untrusted input

- Card text is escaped, so it cannot add HTML or scripts to the page.
- `name` must be a plain file name: cards are only written inside the output folder.
- `image` may point to any local file the user can read, and that picture then appears on the
  card. URLs are refused. Check this field before rendering JSON written by someone else,
  and avoid SVG or image files from sources you do not trust.
- Chrome runs with a temporary profile and with its sandbox on, except as root or with
  `--no-sandbox`.
