import shutil, os
from pathlib import Path

def on_post_build(config):
    docs_dir = Path(config['docs_dir'])
    site_dir = Path(config['site_dir'])
    for md in docs_dir.rglob('*.md'):
        rel = md.relative_to(docs_dir)
        dest = site_dir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(md, dest)