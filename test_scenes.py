import unittest
from pathlib import Path
from html.parser import HTMLParser
class Parse(HTMLParser):
 def __init__(self):super().__init__();self.h=0;self.external=[];self.scripts=0
 def handle_starttag(self,tag,attrs):
  if tag=="h1":self.h+=1
  if tag=="script":self.scripts+=1
  for k,v in attrs:
   if k in ("src","href") and v and (":" in v or v.startswith("//")):self.external.append(v)
class Tests(unittest.TestCase):
 def test_scenes(self):
  for name in ("start","break","end"):
   p=Parse();p.feed(Path("scenes",name+".html").read_text());self.assertEqual(p.h,1);self.assertEqual(p.scripts,0);self.assertFalse(p.external)
 def test_css(self):self.assertIn("prefers-reduced-motion",Path("scenes/style.css").read_text())
 def test_offline(self):
  self.assertNotIn("url(",Path("scenes/style.css").read_text())
