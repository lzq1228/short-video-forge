"""Offline, read-only video prompt assembly. No generation or dispatch."""
import argparse, hashlib, json, re, sys
from pathlib import Path

STYLE = '画幅 摄影类型 曝光 色调 饱和度 镜头感 背景 光源/阴影 材质 后期'.split()
FIELDS = 'start cause action camera end sound'.split()

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def unique(items):
    out = {}
    for key, value in items:
        need(key not in out, '重复键 '+key)
        out[key] = value
    return out

def text(x, where):
    need(isinstance(x,str) and x.strip() and x.strip() == x and '\n' not in x and '\r' not in x, where+' 需要单行原文')
    need(not re.fullmatch(r'(同上|略|待填|省略|按分镜|见上文|TBD|…+|\.{3,}|\[.*\])', x), where+' 有占位内容')
    return x

def digest(data):
    return hashlib.sha256(data).hexdigest()

def clock(n):
    need(type(n) is int and n >= 0, '时间用非负整数，单位 0.1 秒')
    return f'{n//10}.{n%10}'

def only(obj, fields, where):
    need(isinstance(obj,dict),where+' 需要对象')
    extra=set(obj)-set(fields.split())
    need(not extra,where+' 含未处理字段，不能静默丢弃 '+','.join(sorted(extra)))

def render(doc):
    only(doc,'version source beauty_anchor mode limit total cast style rules segments','定稿')
    version = text(doc['version'],'version')
    mode=doc['mode']
    need(mode in ('real','micro','other'),'模式应为 real、micro 或 other')
    person = doc['cast']
    need(isinstance(person,dict),'cast 应为角色到定稿描述的映射')
    style = doc['style']
    need(set(style)==set(STYLE),'风格十项不全或拼写错误')
    look = '；'.join(k+'，'+text(style[k],k) for k in STYLE)
    source = doc['source']
    need(isinstance(source,str) and source.strip(),'source 需要有效原文')
    for key in ['rules','segments']:
        need(isinstance(doc[key],list) and doc[key],key+' 不能为空')
    limit=doc['limit']
    need(type(limit) is int and 0<limit<=4000,'核对本次入口上限，不得放宽项目上限')
    total=0
    last=None
    shot_text,parts,results,stats={},{},{},[]
    utterances=[]
    for seg in doc['segments']:
        only(seg,'id ticks cast subject refs shots audio surface locks unoccupied density_waiver density_note','分段')
        sid=text(seg['id'],'段号')
        need(sid not in parts and re.fullmatch('SEG-[0-9]+',sid),sid+' 段号重复或不合法')
        duration=seg['ticks']; clock(duration)
        need(40<=duration<=300,sid+' 单段时长超界')
        need(isinstance(seg['cast'],list) and len(set(seg['cast']))==len(seg['cast']),sid+' 角色表异常')
        names=seg['cast']
        need(not person or names or seg.get('unoccupied') is True,sid+' 角色遗漏，确属空镜应注明')
        actors='；'.join(text(k,sid)+'，'+text(person[k],k) for k in names)
        head=[f'{clock(duration)} 秒。'+text(seg['subject'],sid),look]
        if actors: head.append(actors)
        refs=seg['refs'];need(isinstance(refs,list),sid+' 参考应为有序列表')
        if refs: head.append('；'.join(text(r,sid) for r in refs))
        rows=[]; cursor=0; speakers=set()
        for shot in seg['shots']:
            only(shot,'id span start cause action camera end sound bridge dialogue',sid)
            key=text(shot['id'],sid); loc=sid+'/'+key
            need(key not in shot_text and re.fullmatch('SH-[0-9]+',key),loc+' 镜号重复或不合法')
            a,b=shot['span']; window=f'{clock(a)}–{clock(b)}s'
            need(a==cursor and a<b<=duration,loc+' 时间断裂、重叠或越界')
            cursor=b
            for field in FIELDS: text(shot[field],loc+' '+field)
            if last is not None and last != shot['start']:
                need('bridge' in shot,loc+' 起点与上镜终点不符，检查道具、动作和人物所知')
            line=window+'。'
            if 'bridge' in shot: line+=text(shot['bridge'],loc)+'。'
            line+='。'.join(shot[k] for k in FIELDS)+'。'
            last=shot['end']
            for cue in shot.get('dialogue',[]):
                only(cue,'span who play words',loc)
                x,y=cue['span']; times=f'{clock(x)}–{clock(y)}s'
                who=text(cue['who'],loc); speakers.add(who)
                need(who in names and a<=x<y<=b,loc+' 说话人未登记或台词越界')
                need(not utterances or utterances[-1][1]<=total+x,loc+' 台词逆序或重叠')
                utterances.append((total+x,total+y))
                need(len(utterances)<3 or utterances[-3][0]+100<=total+x,loc+' 滚动十秒超过两句')
                need(not re.search(r'[。！？!?]+[^。！？!?…」 ]',cue['words']),loc+' 每条台词只放一句')
                line+=times+' '+who+'，'+text(cue['play'],loc)+'「'+text(cue['words'],loc)+'」'
            shot_text[key]=line; rows.append(line)
        need(len(speakers)<=1,sid+' 原生段多人发声，拆分说话段或改配音先行')
        need(cursor==duration,sid+' 未铺满时长')
        tail=[text(seg[k],sid+' '+k) for k in ['audio','surface','locks']]
        need(not speakers or 'no speech' not in tail[0].lower(),sid+' 原声对白与静音冲突')
        full='\n'.join(head+rows+tail)
        for actor in person:
            need(actor in names or actor not in full,sid+' 文中提及未绑定的角色 '+actor)
        need(len(full)<=limit,sid+' 超限，回源调整，不能截断')
        parts[sid]=full
        count=len(''.join(full.split()))
        if mode=='real' and count*100 < 1200*duration:
            if count*100 < 800*duration:
                text(seg.get('density_waiver'),sid+' 低于红线，补写或提供用户明确例外记录 density_waiver')
            else:
                text(seg.get('density_note'),sid+' 密度偏低，核对细节并填 density_note')
        stats.append((sid,clock(duration),len(full),count,round(count*100/duration,2),len(rows),digest(full.encode())))
        total+=duration
    clock(doc['total']);need(doc['total']==total,'总时间不符')
    scopes={**parts,**shot_text}
    for rule in doc['rules']:
        only(rule,'id quote targets','要求')
        rid=text(rule['id'],'R'); need(rid not in results,rid+' 重复要求')
        quote=text(rule['quote'],rid); need(quote in source,rid+' 无法在原文定位')
        targets=rule['targets']; need(isinstance(targets,dict) and targets,rid+' 没有落点')
        for key,needle in targets.items():
            need(key in scopes and text(needle,rid) in scopes[key],rid+' '+key+' 缺少原定内容 '+str(needle))
        results[rid]=quote
    for word in ['美女','帅气','漂亮','好看','颜值']:
        if word in source:
            need(any(word in q for q in results.values()),'外形要求未登记 '+word)
            text(doc.get('beauty_anchor'),'beauty_anchor')
    return version,parts,stats

def unmapped(doc):
    # Report gaps, including repeated phrases. A match alone cannot prove the meaning survived.
    source=doc['source']
    marks=[False]*len(source)
    for rule in doc['rules']:
        q=rule['quote']
        for match in re.finditer(re.escape(q),source):
            left,right=match.span()
            if not all(marks[left:right]):
                marks[left:right]=[True]*(right-left)
                break
    gaps=''.join(' ' if used else ch for ch,used in zip(source,marks))
    return [w for w in gaps.split() if any(ch.isalnum() for ch in w)]

def compare(payload,actual,sid):
    if actual!=payload:
        n=next((i for i,(a,b) in enumerate(zip(payload,actual)) if a!=b),min(len(payload),len(actual)))
        raise ValueError(f'{sid} 交稿与定稿不符，先查第 {payload[:n].count(bytes([10]))+1} 行，含换行与末尾')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('plan',type=Path);p.add_argument('--segment');p.add_argument('--check',type=Path)
    p.add_argument('--lock',help='SHA256 of the approved source bytes')
    p.add_argument('--prompt-lock',help='SHA256 of the approved prompt bytes for this segment')
    args=p.parse_args()
    raw=args.plan.read_bytes(); stamp=digest(raw)
    need(not args.lock or args.lock==stamp,'源版本改变，请先比较原定稿')
    doc=json.loads(raw.decode('utf-8-sig'),object_pairs_hook=unique)
    version,parts,stats=render(doc)
    if args.segment:
        need(args.segment in parts,'段号不存在')
        payload=parts[args.segment].encode('utf-8')
        need(not args.prompt_lock or args.prompt_lock==digest(payload),'当前渲染结果与审定全文摘要不同')
        if args.check:
            need(args.lock and args.prompt_lock,'交稿核对需同时提供 --lock 和 --prompt-lock')
            compare(payload,args.check.read_bytes(),args.segment)
            print(args.segment,'全文逐字节一致',digest(payload))
        else: sys.stdout.buffer.write(payload)
    else:
        need(not args.check and not args.prompt_lock,'请指定 --segment')
        print(version,'source_sha256',stamp)
        if doc['total'] <= 300 and len(parts) > 1:
            print('本稿在 30 秒以内且含多段，请核实演练、原有拆段批准或局部返修范围。镜头数量不决定请求次数。')
        print('段 秒 全字符 非空白 每10秒 镜数 prompt_sha256')
        for row in stats: print(*row)
        for rule in doc['rules']: print(rule['id'],rule['quote'],json.dumps(rule['targets'],ensure_ascii=False,sort_keys=True))
        print('未映射原文片段，逐项核对',json.dumps(unmapped(doc),ensure_ascii=False))
        print('仅核结构和指定摘句，须独立复核原文覆盖、因果、参考实物、授权与成片。')

if __name__=='__main__':
    try: main()
    except (OSError,ValueError,KeyError,TypeError,AttributeError,IndexError) as exc:
        print('未通过',exc,file=sys.stderr);sys.exit(2)
