# Chrome extension privacy policies

Public privacy policy pages for Chrome extensions published by 윤주컴퍼니 (Jiseong Yun).
Served by GitHub Pages: https://yjs121256.github.io/chrome-extension-policies/

## Layout

```
index.html                          list of all extension policies
<extension-slug>/privacy.html       one folder per extension
<extension-slug>/PRIVACY_POLICY.md  markdown source of that policy
build.py                            builds privacy.html from markdown and regenerates index.html
.github/workflows/pages.yml         deploys the site to GitHub Pages on every push to main
```

## Add a new extension

```
python3 build.py <extension-slug> /path/to/PRIVACY_POLICY.md "<Extension name>"
git add -A && git commit -m "Add <extension-slug> privacy policy" && git push
```

The page will be at `https://yjs121256.github.io/chrome-extension-policies/<extension-slug>/privacy.html`.

Contact: yjs121256@gmail.com
