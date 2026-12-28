"""Run the actual embedded installer code without touching a gate."""
import re
from pathlib import Path

source = (Path(__file__).resolve().parents[1] / 'history.sh').read_text()
exec(source.split('# BEGIN history navigation')[1].split('retro_nav =')[0])

config = """<a data-x='1' href='./config.htm?v=1' class='active dropdown-item'><b>Settings</b></a>"""
old = """<a href='connection_history.htm?v=1'>History</a>"""
current = """<a href="./retro/history.html#event" class="custom">History</a>"""
external = """<a href="https://other.invalid/retro/history.html">Other</a>"""
cases = [
    (config, 1),
    ('<nav><a href="/info.htm">System</a></nav>', 1),
    ('<div class="dropdown-menu"><A HREF="#" class="dropdown-item active"> Configuration </A></div>', 1),
    ('<nav>'+old+old+config+'</nav>', 1),
    ('<nav>'+current+old+current+config+'</nav>', 1),
    ('<nav>'+external+config+'</nav>', 1),
    ('<nav>'+config+'</nav><nav>'+config+'</nav>', 2),
    ('<script>const s="history";</script><!--'+config+'-->', 0),
    ('<a href="config.htm">Body link</a>', 0),
    ('<nav><a href="help.htm">Help</a></nav>', 0),
    ('<a class="dropdown-item" href="config.htm">\r\nConfig</a>\r\n',1),
    ("""<div class="dropdown-content"><a ${isActive( "/config.htm" )}>Setup</a></div>""",1),
    ("""<a ${isActive('/connection_history.htm')}>Old</a>""",1)
]
for n,(original,count) in enumerate(cases,1):
    retro = 'isActive' in original
    result, matched = patch_history_menu(original, retro)
    assert result.replace(external,'').count(HISTORY_PATH)==count, (n,result)
    assert patch_history_menu(result, retro)[0]==result, n
    assert OLD_HISTORY not in result and bool(count)==matched, n
    if not count:
        assert result==original
    for unchanged in (current,external,config):
        if unchanged in original:
            assert unchanged in result
print('PASS',len(cases),'menu cases including second application')
