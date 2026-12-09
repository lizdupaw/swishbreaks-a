# Builds index.html from template.html (inlines the logo SVG). Assets stay as files in ./assets.
t=open('template.html').read()
open('index.html','w').write(t.replace('LOGO_SVG',open('logo.svgfrag').read()))
