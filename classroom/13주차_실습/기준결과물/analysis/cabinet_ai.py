#!/usr/bin/env python3
"""국무회의 안건·발언에서 AI·에이전트가 언제부터 얼마나 다뤄졌나 (12주차 자료분석)

출처: 대한민국 정책브리핑 국무회의 브리핑(https://www.korea.kr/briefing/stateCouncilList.do)
      첨부 「의사일정」·「모두말씀」을 korea-cabinet-stp 저장소가 가공한 자료.
      공공누리 제1유형(출처표시).

표준 라이브러리만 씀. 두 가지 쓰임:

  # 1) 분석(학생이 다시 돌리는 명령) — ta/analysis/data/*.csv 를 읽어 out/*.csv 를 씀
  python3 cabinet_ai.py --data data --out out

  # 2) 추출(강의자가 한 번) — korea-cabinet-stp/data/rest/*.json 에서 최소 CSV를 만듦
  python3 cabinet_ai.py --extract-from /경로/korea-cabinet-stp/data/rest --data data
"""
import argparse
import csv
import glob
import json
import os
import re
import sys
from collections import defaultdict

SOURCE_LINE = ('# 출처: 대한민국 정책브리핑 국무회의 브리핑(https://www.korea.kr/briefing/stateCouncilList.do) '
               '첨부 「의사일정」「모두말씀」을 korea-cabinet-stp 저장소가 가공한 2차 자료. '
               '공공누리 제1유형(출처표시). 기간 2018-09-04~2026-07-21. 발언은 2020-02-25부터. '
               '의안 심의는 비공개라 담기지 않음.')

# ── 낱말 규칙 ─────────────────────────────────────────────────────
# AI 핵심어: '인공지능' 또는 영문 대문자 'AI'·'AX'(앞뒤가 영문·숫자가 아닐 때만 — TRAIN 같은 낱말 속 일치를 막음)
RE_AI = re.compile(r'인공지능|(?<![A-Za-z0-9])A[IX](?![A-Za-z0-9])')
# 점검용: 소문자·혼합 표기 'ai'(대문자 규칙이 놓치는 표기가 있는지 보려고 셈. 집계에는 넣지 않음)
RE_AI_LOWER = re.compile(r'(?<![A-Za-z0-9])(ai|Ai|aI)(?![A-Za-z0-9])')
# 에이전트: 한글·영문 표기 모두
RE_AGENT = re.compile(r'에이전트|에이전틱|agent', re.I)
# 지능정보: 「지능정보화 기본법」 등 정보화 일반 용어. AI와 겹치지만 같지 않아 따로 셈
RE_JINEUNG = re.compile(r'지능정보')
# 제외(세지 않음): '지능형'(로봇·교통·전력망 분야 이름)
RE_JINEUNGHYEONG = re.compile(r'지능형')
# 오탐 점검: 'AI' 앞뒤 30자 안에 가축 방역 낱말이 있으면 조류인플루엔자(AI)로 보고 뺌
RE_BIRD_WORD = re.compile(r'조류\s?인플루엔자')   # 점검용: 풀어 쓴 표기가 있는지
RE_BIRD = re.compile(r'조류|가축|방역|인플루엔자|살처분|철새|구제역')
# 근접 규칙(후보 고르기용): AI 핵심어(인공지능·AI·AX)와 행정·민원·공무원·정부가 어느 쪽이 먼저든 10자 안에 붙어 나올 때.
# 이 규칙은 후보만 고름. 정부 업무 활용 맥락의 판정은 사람이 읽고 가른 manual/govuse_manual.csv를 따름
_AIW = r'(?:인공지능|(?<![A-Za-z0-9])A[IX](?![A-Za-z0-9]))'
RE_GOVUSE = re.compile(_AIW + r'.{0,10}(?:행정|민원|공무원|정부)|(?:행정|민원|공무원|정부).{0,10}' + _AIW)
# 점검용: 경계 없이 찾은 'AI'(낱말 속 일치가 있는지), 변이 표기(규칙 밖 표기가 있는지)
RE_AI_NOBOUND = re.compile(r'AI')
RE_AI_BOUND = re.compile(r'(?<![A-Za-z0-9])AI(?![A-Za-z0-9])')
VARIANTS = {'생성형': r'생성형', 'GPT': r'GPT', '거대언어': r'거대언어', 'LLM': r'LLM',
            '인공 지능(띄어 씀)': r'인공 지능', '에이 아이': r'에이\s?아이', '챗봇': r'챗봇',
            'LAM(행동모델)': r'LAM|행동모델'}
MANUAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'manual', 'govuse_manual.csv')   # 사람이 만든 입력 파일(out/ 밖에 둠 — out/를 지워도 남음). 코드는 읽기만 함
CLASSES = ('행정 사무', '재난·환경', '교육', '범위 밖')


def textchecks(check, kind, text):
    """규칙 점검 항목을 코드에서 셈(match_check.csv)"""
    check[f'{kind}:AI 경계 없이 찾은 수'] += len(RE_AI_NOBOUND.findall(text))
    check[f'{kind}:AI 경계 규칙으로 찾은 수'] += len(RE_AI_BOUND.findall(text))
    for name, pat in VARIANTS.items():
        check[f'{kind}:변이 표기 {name}'] += bool(re.search(pat, text))


def ai_hits(text):
    """AI 핵심어 일치 목록(조류인플루엔자 오탐을 뺀 것)과 뺀 수"""
    keep, dropped = [], 0
    for m in RE_AI.finditer(text):
        if m.group(0) in ('AI', 'AX'):
            window = text[max(0, m.start() - 30):m.end() + 30]
            if RE_BIRD.search(window):
                dropped += 1
                continue
        keep.append(m.group(0))
    return keep, dropped


# ── CSV 읽고 쓰기 ─────────────────────────────────────────────────
def read_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        lines = [ln for ln in f if not ln.startswith('#')]
    return list(csv.DictReader(lines))


def write_csv(path, header, rows, source=True):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        if source:
            f.write(SOURCE_LINE + '\n')
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow([r.get(h, '') for h in header])


# ── 1) 추출 ───────────────────────────────────────────────────────
def load_json(rest, prefix):
    out = []
    for p in sorted(glob.glob(os.path.join(rest, prefix + '.*.json'))):
        with open(p, encoding='utf-8') as f:
            out.extend(json.load(f))
    if not out:
        sys.exit(f'{rest}에 {prefix}.*.json이 없음')
    return out


def extract(rest, data):
    os.makedirs(data, exist_ok=True)
    meetings = load_json(rest, 'meeting')
    write_csv(os.path.join(data, 'meetings.csv'), ['key', 'year', 'held_on', 'source_url'], meetings)
    agenda = load_json(rest, 'agenda_item')
    for a in agenda:
        a['tags'] = ';'.join(a.get('tags') or [])
    write_csv(os.path.join(data, 'agenda_items.csv'),
              ['meeting_key', 'held_on', 'category', 'role', 'ministry_id', 'tags', 'title'], agenda)
    reports = load_json(rest, 'report_item')
    write_csv(os.path.join(data, 'report_items.csv'),
              ['meeting_key', 'held_on', 'section', 'ministry_id', 'title'], reports)
    utt = load_json(rest, 'utterance')
    write_csv(os.path.join(data, 'utterances.csv'),
              ['meeting_key', 'ord', 'held_on', 'speaker_type', 'speaker_raw', 'body'], utt)
    print(f'추출: 회의 {len(meetings)} · 안건 {len(agenda)} · 보고 {len(reports)} · 발언 {len(utt)} → {data}')


# ── 2) 분석 ───────────────────────────────────────────────────────
def analyze(data, out):
    os.makedirs(out, exist_ok=True)
    M = read_csv(os.path.join(data, 'meetings.csv'))
    A = read_csv(os.path.join(data, 'agenda_items.csv'))
    R = read_csv(os.path.join(data, 'report_items.csv'))
    U = read_csv(os.path.join(data, 'utterances.csv'))
    years = sorted({m['held_on'][:4] for m in M})
    y = lambda d: d[:4]

    meetings_by_year = defaultdict(set)
    for m in M:
        meetings_by_year[y(m['held_on'])].add(m['key'])

    records = []          # 일치한 레코드 전부(읽어 볼 수 있게)
    check = defaultdict(int)

    # 안건·보고
    ag = defaultdict(lambda: defaultdict(int))
    ag_meet = defaultdict(set)
    for kind, rows in (('안건', A), ('보고', R)):
        for a in rows:
            yr = y(a['held_on'])
            t = a['title']
            hits, drop = ai_hits(t)
            check[f'{kind}:조류인플루엔자로 뺀 AI'] += drop
            check[f'{kind}:소문자 ai 표기'] += len(RE_AI_LOWER.findall(t))
            check[f'{kind}:지능형(세지 않음)'] += bool(RE_JINEUNGHYEONG.search(t))
            check[f'{kind}:AX 일치'] += hits.count('AX')
            check[f'{kind}:조류인플루엔자를 풀어 쓴 레코드'] += bool(RE_BIRD_WORD.search(t))
            textchecks(check, kind, t)
            ag[yr][f'{kind}_전체'] += 1
            if kind == '안건':
                ag[yr]['정책안건_전체'] += a['role'] == '정책안건'
                ag[yr]['AI태그_안건'] += 'AI' in a['tags'].split(';')
                if 'AI' in a['tags'].split(';') and not hits:
                    check['안건:AI 태그인데 제목에 AI 낱말 없음'] += 1
            if hits:
                ag[yr][f'AI제목_{kind}'] += 1
                if kind == '안건':
                    ag[yr]['AI제목_정책안건'] += a['role'] == '정책안건'
                    ag_meet[yr].add(a['meeting_key'])
            if RE_AGENT.search(t):
                ag[yr][f'에이전트_{kind}'] += 1
            if RE_JINEUNG.search(t):
                ag[yr][f'지능정보_{kind}'] += 1
            if hits or RE_AGENT.search(t) or RE_JINEUNG.search(t):
                records.append({'레코드': f"{kind} {a['meeting_key']} {t}", '구분': kind, 'held_on': a['held_on'], 'meeting_key': a['meeting_key'],
                                '부처_화자': a.get('ministry_id', ''), '종류': a.get('category') or a.get('section', ''),
                                'AI낱말': ';'.join(hits), '에이전트': int(bool(RE_AGENT.search(t))),
                                '지능정보': int(bool(RE_JINEUNG.search(t))),
                                '근접규칙': int(bool(RE_GOVUSE.search(t))), '본문': t})

    # 발언(한 줄 = 문서의 한 문단·한 줄. 해마다 줄 나눔이 달라 회의 수로도 셈)
    ut = defaultdict(lambda: defaultdict(int))
    ut_meet = defaultdict(set)
    ut_ai_meet = defaultdict(set)
    ut_agent_meet = defaultdict(set)
    for u in U:
        yr = y(u['held_on'])
        b = u['body']
        hits, drop = ai_hits(b)
        check['발언:조류인플루엔자로 뺀 AI'] += drop
        check['발언:소문자 ai 표기'] += len(RE_AI_LOWER.findall(b))
        check['발언:지능형(세지 않음)'] += bool(RE_JINEUNGHYEONG.search(b))
        check['발언:AX 일치'] += hits.count('AX')
        check['발언:조류인플루엔자를 풀어 쓴 레코드'] += bool(RE_BIRD_WORD.search(b))
        textchecks(check, '발언', b)
        ut_meet[yr].add(u['meeting_key'])
        ut[yr]['발언_단위'] += 1
        ut[yr]['발언_글자'] += len(b)
        if hits:
            ut[yr]['AI_단위'] += 1
            ut[yr]['AI_낱말수'] += len(hits)
            ut_ai_meet[yr].add(u['meeting_key'])
        if RE_AGENT.search(b):
            ut[yr]['에이전트_단위'] += 1
            ut_agent_meet[yr].add(u['meeting_key'])
        if RE_JINEUNG.search(b):
            ut[yr]['지능정보_단위'] += 1
        if hits or RE_AGENT.search(b):
            m = RE_GOVUSE.search(b) or RE_AI.search(b) or RE_AGENT.search(b)   # 정부 업무 맥락이면 그 자리를 보여 줌
            records.append({'레코드': f"발언 {u['meeting_key']}#{u['ord']}", '구분': '발언', 'held_on': u['held_on'], 'meeting_key': u['meeting_key'],
                            '부처_화자': u['speaker_raw'], '종류': u['speaker_type'],
                            'AI낱말': ';'.join(hits), '에이전트': int(bool(RE_AGENT.search(b))),
                            '지능정보': int(bool(RE_JINEUNG.search(b))),
                            '근접규칙': int(bool(RE_GOVUSE.search(b))),
                            '본문': b[max(0, m.start() - 60):m.end() + 60].replace('\n', ' ')})

    # 연도별 안건 표
    rows = []
    for yr in years:
        d = ag[yr]
        tot = d['안건_전체']
        rows.append({'연도': yr, '회의수': len(meetings_by_year[yr]), '안건_전체': tot,
                     '정책안건_전체': d['정책안건_전체'],
                     'AI제목_안건': d['AI제목_안건'], 'AI제목_정책안건': d['AI제목_정책안건'],
                     'AI제목_비율_퍼센트': f"{100 * d['AI제목_안건'] / tot:.2f}" if tot else '',
                     'AI제목_안건이_있는_회의수': len(ag_meet[yr]),
                     'AI태그_안건': d['AI태그_안건'], '지능정보_안건': d['지능정보_안건'],
                     '에이전트_안건': d['에이전트_안건'],
                     '보고_전체': d['보고_전체'], 'AI제목_보고': d['AI제목_보고'],
                     '에이전트_보고': d['에이전트_보고']})
    head = list(rows[0].keys())
    total = {'연도': '합계'}
    for h in head[1:]:
        if h == 'AI제목_비율_퍼센트':
            continue
        total[h] = sum(int(r[h]) for r in rows)
    total['AI제목_비율_퍼센트'] = f"{100 * total['AI제목_안건'] / total['안건_전체']:.2f}"
    rows.append(total)
    write_csv(os.path.join(out, 'agenda_by_year.csv'), head, rows)

    # 연도별 발언 표
    rows = []
    for yr in years:
        d = ut[yr]
        nm = len(ut_meet[yr])
        rows.append({'연도': yr, '회의수': len(meetings_by_year[yr]), '발언_수록_회의수': nm,
                     '발언_단위': d['발언_단위'], '발언_글자': d['발언_글자'],
                     'AI_단위': d['AI_단위'], 'AI_낱말수': d['AI_낱말수'],
                     'AI_언급_회의수': len(ut_ai_meet[yr]),
                     'AI_언급_회의_비율_퍼센트': f'{100 * len(ut_ai_meet[yr]) / nm:.1f}' if nm else '',
                     'AI_낱말_만자당': f"{10000 * d['AI_낱말수'] / d['발언_글자']:.2f}" if d['발언_글자'] else '',
                     '에이전트_단위': d['에이전트_단위'], '에이전트_언급_회의수': len(ut_agent_meet[yr]),
                     '지능정보_단위': d['지능정보_단위']})
    head = list(rows[0].keys())
    write_csv(os.path.join(out, 'utterance_by_year.csv'), head, rows)

    # 일치 레코드 목록
    records.sort(key=lambda r: (r['held_on'], r['구분']))
    write_csv(os.path.join(out, 'ai_records.csv'),
              ['레코드', '구분', 'held_on', 'meeting_key', '부처_화자', '종류', 'AI낱말', '에이전트', '지능정보',
               '근접규칙', '본문'], records)

    # 사람이 가른 정부 업무 활용 맥락(manual/govuse_manual.csv) — 대상은 AI 핵심어가 맞은 레코드 전부
    target = {r['레코드']: r for r in records if r['AI낱말']}
    manual_path = MANUAL
    manual = {}
    if not os.path.exists(manual_path):
        sys.exit(f'사람이 만든 분류 파일이 없음: {manual_path} — 정부 업무 활용 맥락을 셀 수 없어 멈춤')
    for m in read_csv(manual_path):
        manual[m['레코드']] = m
        if m['분류'] not in CLASSES:
            check['수동분류:분류 이름이 규칙 밖'] += 1
    check['수동분류:대상 레코드(AI 핵심어 일치)'] = len(target)
    check['수동분류:분류 없는 대상 레코드'] = sum(k not in manual for k in target)
    check['수동분류:대상에 없는 분류 행'] = sum(k not in target for k in manual)
    if check['수동분류:분류 없는 대상 레코드']:
        sys.exit(f"분류 없는 대상 레코드 {check['수동분류:분류 없는 대상 레코드']}건 — manual/govuse_manual.csv에 분류를 더한 뒤 다시 돌림")

    # 낱말 규칙 점검
    rows = [{'점검': k, '건수': v} for k, v in sorted(check.items())]
    write_csv(os.path.join(out, 'match_check.csv'), ['점검', '건수'], rows)

    # 요약(증거표에 옮길 값)
    ai_agenda = [r for r in records if r['구분'] == '안건' and r['AI낱말']]
    ai_utt = [r for r in records if r['구분'] == '발언' and r['AI낱말']]
    gov = [r for r in records if r['근접규칙'] == 1]
    cls = defaultdict(int)
    cls_meet = defaultdict(set)
    for k, r in target.items():
        c = manual.get(k, {}).get('분류', '미분류')
        cls[(r['구분'], c)] += 1
        cls_meet[c].add(r['meeting_key'])
    summ = [
        ('안건_전체', len(A)),
        ('AI제목_안건', len(ai_agenda)),
        ('AI제목_안건_비율_퍼센트', f'{100 * len(ai_agenda) / len(A):.2f}'),
        ('AI제목_안건_첫_날짜', ai_agenda[0]['held_on'] if ai_agenda else ''),
        ('AI제목_안건_중_법률공포안', sum(r['종류'] == '법률공포안' for r in ai_agenda)),
        ('AI제목_안건_2025-08-18_하루', sum(r['held_on'] == '2025-08-18' for r in ai_agenda)),
        ('에이전트_낱말_안건_보고_발언_합', sum(r['에이전트'] for r in records)),
        ('발언_AI_단위', len(ai_utt)),
        ('발언_AI_단위_중_대통령', sum(r['종류'] == '대통령' for r in ai_utt)),
        ('발언_AI_첫_날짜', ai_utt[0]['held_on'] if ai_utt else ''),
        ('발언_수록_회의수_2020_2023', sum(len(ut_meet[k]) for k in ('2020', '2021', '2022', '2023'))),
        ('발언_AI_언급_회의수_2020_2023', sum(len(ut_ai_meet[k]) for k in ('2020', '2021', '2022', '2023'))),
        ('발언_AI_언급_회의수_합', sum(len(v) for v in ut_ai_meet.values())),
        ('발언_수록_회의수_합', sum(len(v) for v in ut_meet.values())),
        ('근접규칙_레코드', len(gov)),
        ('근접규칙_목록', ' / '.join(f"{r['held_on']} {r['구분']} {r['부처_화자']}: {r['본문'][:100].strip()}" for r in gov)),
        ('맥락분류_대상_레코드', len(target)),
        ('맥락분류_미분류', sum(v for (g, c), v in cls.items() if c == '미분류')),
    ]
    for c in CLASSES:
        summ.append((f'맥락분류_{c}', sum(v for (g, cc), v in cls.items() if cc == c)))
        summ.append((f'맥락분류_{c}_구분별', ' · '.join(f'{g} {cls[(g, c)]}' for g in ('안건', '보고', '발언') if cls[(g, c)])))
        summ.append((f'맥락분류_{c}_회의수', len(cls_meet[c])))
    summ += [
        ('정부업무활용맥락_합(행정 사무+재난·환경+교육)', sum(v for (g, c), v in cls.items() if c in CLASSES[:3])),
    ]
    write_csv(os.path.join(out, 'summary.csv'), ['항목', '값'], [{'항목': k, '값': v} for k, v in summ])
    for k, v in summ:
        print(f'{k}: {v}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--data', required=True, help='최소 자료 CSV 폴더(ta/analysis/data)')
    ap.add_argument('--out', help='결과 CSV 폴더(ta/analysis/out)')
    ap.add_argument('--extract-from', help='korea-cabinet-stp/data/rest 경로(추출할 때만)')
    a = ap.parse_args()
    if a.extract_from:
        extract(a.extract_from, a.data)
    if a.out:
        analyze(a.data, a.out)
    if not (a.extract_from or a.out):
        ap.error('--out 또는 --extract-from 가운데 하나는 줘야 함')


if __name__ == '__main__':
    main()
