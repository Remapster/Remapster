import re,html,sys
for f in sys.argv[1:]:
  t=open('style-guide/'+f+'.html').read()
  t=re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>','',t,flags=re.S)
  t=re.sub(r'<[^>]*\bid="([^"]+)"[^>]*>',r'\n[\1] ',t)
  t=html.unescape(re.sub(r'<[^>]+>','',t)); print('=====',f); print(re.sub(r'\n\s*\n+','\n',t))
