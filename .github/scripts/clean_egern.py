import re, os
def clean(src, dst):
    if not os.path.exists(src):
        return
    text = open(src).read()
    # point referenced rule/module/geoip at own forks
    text = text.replace('github.com/IBL3ND/', 'github.com/emby999/')
    text = text.replace('raw.githubusercontent.com/IBL3ND/', 'raw.githubusercontent.com/emby999/')
    text = text.replace('iBL3ND-DNS', 'Egern-DNS')
    # drop promo/unlock modules (reven) and any iBL3ND signature lines
    lines, out, skip = text.splitlines(), [], False
    for line in lines:
        if re.match(r'^- url:.*(reven\.|lovebabyforever|jsforbaby)', line):
            skip = True
            continue
        if skip and re.match(r'^  ', line):
            continue
        skip = False
        if re.search(r'iBL3ND|IBL3ND', line) and 'emby999' not in line:
            continue
        out.append(line)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w').write('\n'.join(out) + '\n')
clean('IBL3ND/iBL3ND.yaml', 'clean/egern.yaml')
clean('iBL3ND-DNS.yaml', 'clean/egern-dns.yaml')
