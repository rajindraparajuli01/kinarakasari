# What Nepal watches and searches right now (free, 3 quota units): YouTube Nepal chart (all + news) and Google Trends Nepal. usage: python3 trends.py
# Titles are other people's words: use them to choose topics, never as facts.
import subprocess,re,html,yt
for name,c in (('YouTube Nepal, all',''),('YouTube Nepal, news','&videoCategoryId=25')):
    r=yt.data(yt.proxy('kina','GET',f'{yt.G}/youtube/v3/videos?part=snippet,statistics&chart=mostPopular&regionCode=NP&maxResults=30{c}'))
    print('##',name,'' if 'items' in r else str(r)[:200])
    for v in r.get('items',[]): print(v['statistics'].get('viewCount'),v['snippet']['publishedAt'][5:13],'|',v['snippet']['channelTitle'][:20],'|',v['snippet']['title'][:100])
x=subprocess.run(['curl','-s','-m','25','https://trends.google.com/trending/rss?geo=NP'],capture_output=True,text=True).stdout
print('## Google Trends Nepal')
for i in re.findall(r'<item>(.*?)</item>',x,re.S):
    print(re.search(r'approx_traffic>(.*?)<',i).group(1),html.unescape(re.search(r'<title>(.*?)</title>',i).group(1)),'|',html.unescape((re.findall(r'news_item_title>(.*?)<',i) or [''])[0])[:90])
