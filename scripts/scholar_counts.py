"""Read six public Google Scholar records in a single request; no credentials."""
import argparse
from datetime import datetime,timezone
from html.parser import HTMLParser
from pathlib import Path
import json
import os
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit, parse_qs
from urllib.request import Request, urlopen

USER = 'NJS61NoAAAAJ'
PROFILE = 'https://scholar.google.com/citations?user=' + USER + '&hl=en&pagesize=100'
PAPERS = { # Stable Google Scholar record -> arXiv ID
    'Se3iqnhoufwC':'2601.06407',
    '_kc_bZDykSQC':'2610.31272',
    'qjMakFHDy7sC':'2402.10052',
    'UeHWp8X0CEIC':'2406.11657',
    'zYLM7Y9cAGgC':'2507.21134',
    'Tyk-4Ss8FVUC':'2510.16054',
}

class Profile(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows={}
        self.paper=None
        self.number=None
        self.active=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='tr':
            self.paper=self.number=None
        if tag!='a': return
        classes=a.get('class','').split()
        if 'gsc_a_at' in classes:
            query=parse_qs(urlsplit(a.get('href','')).query)
            who,_,key=query.get('citation_for_view',[''])[0].partition(':')
            if who==USER: self.paper=PAPERS.get(key)
        if 'gsc_a_ac' in classes and self.paper:
            self.active=True
            self.number=''
    def handle_data(self,s):
        if self.active: self.number+=s
    def handle_endtag(self,tag):
        if tag=='a': self.active=False
        if tag=='tr' and self.paper:
            raw=(self.number or '').strip().replace(',','')
            if not raw.isascii() or not raw.isdecimal() or not 0<int(raw)<100000000:
                raise ValueError('Missing or invalid count for '+self.paper)
            if self.paper in self.rows: raise ValueError('Duplicate record for '+self.paper)
            self.rows[self.paper]=int(raw)
            self.paper=None

def parse(html):
    parser=Profile()
    parser.feed(html)
    parser.close()
    if set(parser.rows)!=set(PAPERS.values()):
        raise ValueError('Incomplete Scholar response. Keeping all prior counts.')
    return parser.rows

def fetch():
    with urlopen(Request(PROFILE,headers={'Accept':'text/html'}),timeout=20) as response:
        if urlsplit(response.geturl()).hostname!='scholar.google.com':
            raise ValueError('Unexpected redirect from Scholar')
        return parse(response.read(3_000_000).decode(response.headers.get_content_charset() or 'utf-8','replace'))

def save(target,counts):
    data={'as_of':datetime.now(timezone.utc).date().isoformat(),'counts':counts}
    with NamedTemporaryFile(mode='w',encoding='utf-8',dir=target.parent,delete=False) as f:
        json.dump(data, f, indent=2, sort_keys=True)
        f.write('\n')
    os.replace(f.name,target)
    return data

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('output',type=Path)
    ap.add_argument('--from-html',type=Path,help='Offline copy of the public profile for tests')
    args=ap.parse_args()
    counts=parse(args.from_html.read_bytes().decode('latin1')) if args.from_html else fetch()
    print(save(args.output,counts))
