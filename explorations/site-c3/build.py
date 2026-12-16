# Builds index.html from template.html (inlines the logo SVG). Assets stay as files in ./assets.
t=open('template.html').read()
open('index.html','w').write(t.replace('LOGO_SVG',open('logo.svgfrag').read()))

# Globe Option B is now the default homepage globe (original kept as globe-a.html)
import runpy;runpy.run_path('build_globe_b.py')

# C3 12/16: inner pages (watch, about, community, learn, join-*) from the client Page Copy doc
runpy.run_path('build_pages.py')
