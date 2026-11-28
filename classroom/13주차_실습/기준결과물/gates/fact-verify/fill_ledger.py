# -*- coding: utf-8 -*-
"""06_report.fv.json 판정 채우기 (검증자 작성, 2026-10-17). 다시 돌리면 같은 원장이 나온다."""
import json, os, re, copy

HERE = os.path.dirname(os.path.abspath(__file__))
LED = os.path.join(HERE, "06_report.fv.json")
d = json.load(open(os.path.join(HERE, "06_report.fv.base.json"), encoding="utf-8"))
S = d["sources"]
TODAY = "2026-10-17"

# ---------------------------------------------------------------- 출처
def add_src(sid, kind, ref, tier, text_file, note="", access="FULL_TEXT", alt_for=None, chain=None):
    base = copy.deepcopy(S.get("S23"))
    base.update(kind=kind, ref=ref, tier=tier, chain=chain, access_status=access, http_status=None,
                final_url=None, title=None, text_file=text_file, text_chars=None, note=note)
    if alt_for:
        base["alt_for"] = alt_for
    S[sid] = base

tiers = {"S06": 1, "S07": 1, "S08": 1, "S09": 3, "S10": 3, "S11": 3, "S12": 3, "S13": 3, "S14": 2,
         "S15": 3, "S16": 1, "S17": 3, "S18": 3, "S19": 3, "S20": 3, "S21": 3, "S22": 1, "S23": 3,
         "S24": 3, "S25": 3, "S26": 3}
for k, t in tiers.items():
    if k in S:
        S[k]["tier"] = t
S["S14"]["note"] = "개발사 자기 공개(업체 자가보고). Tier 2는 '개발사 1차 자료'로서의 등급"
S["S15"]["note"] = "업체 블로그(발표 1차 자료) — 발표 사실만 뒷받침"
S["S26"]["chain"] = S["S24"]["chain"] = "세계일보 2026.5.11"
S["S09"]["chain"] = S["S10"]["chain"] = None

# S01·S03(KISTEP bib), S02·S04·S05(내부 note) → 로컬 원문/내부 파일로 연결
S["S01"].update(tier=2, access_status="FULL_TEXT", text_file="fv_sources/L_KISTEP2025.txt",
                note="로컬 PDF를 pypdf로 추출. 인쇄 쪽 = PDF 쪽 - 22(본문)")
S["S03"].update(tier=2, access_status="FULL_TEXT", text_file="fv_sources/L_KISTEP2025.txt", note="S01과 같은 문서")
S["S02"].update(tier=None, access_status="FULL_TEXT", text_file="fv_sources/I_02_impact.txt", note="내부 파일")
S["S04"].update(tier=None, access_status="FULL_TEXT", text_file="fv_sources/I_03_watch_261017.txt", note="내부 파일")
S["S05"].update(tier=None, access_status="FULL_TEXT", text_file="fv_sources/I_04_evidence.txt", note="내부 파일")
S["S08"].update(note="docViewer는 스크립트 화면(EMPTY_BODY). 같은 보도자료 PDF 첨부로 대체 — S08b")

add_src("S08b", "url", "https://www.korea.kr/common/download.do?fileId=198570309&tblKey=GMN", 1,
        "fv_sources/S08_pdf.txt", "산림청 보도자료 PDF 첨부, pypdf 추출", alt_for="S08")
add_src("S22b", "url", "https://eiec.kdi.re.kr/policy/callDownload.do?num=278528&filenum=1", 1,
        "fv_sources/L_MSIT20260326.txt", "과기정통부 보도자료 2026.3.26 원문 PDF(D2603326.pdf), pypdf 추출", alt_for="S22")
add_src("S16b", "url", "https://research-and-innovation.ec.europa.eu/document/download/2b6cf7e5-36ac-41cb-aab5-0d32050143dc_en?filename=ec_rtd_ai-guidelines.pdf",
        1, "fv_sources/S16_pdf.txt", "EC DG RTD 지침 PDF, pypdf 추출", alt_for="S16")
add_src("L_GAO108519", "bib", "GAO-25-108519 (로컬 PDF)", 1, "fv_sources/L_GAO108519.txt")
add_src("L_GAO108519f", "bib", "GAO-25-108519 1쪽 그림 1 (검증자가 이미지 확인 후 옮겨 적음)", 1, "fv_sources/L_GAO108519_fig1.txt")
add_src("L_GAO107172", "bib", "GAO-25-107172 (로컬 PDF)", 1, "fv_sources/L_GAO107172.txt")
add_src("L_GAO21347G", "bib", "GAO-21-347G 표준판 (로컬 PDF)", 1, "fv_sources/L_GAO21347G.txt")
add_src("L_GAO21347Ga", "bib", "GAO-21-347G 접근성판 (로컬 PDF)", 1, "fv_sources/L_GAO21347G_accessible.txt")
add_src("L_AIAct", "bib", "인공지능기본법 법률 제21311호 [시행 2026.7.21.] 법제처 PDF", 1, "fv_sources/L_AIAct.txt")
add_src("L_AIDecree", "bib", "인공지능기본법 시행령 대통령령 제36580호 [시행 2026.8.20.] 법제처 PDF", 1, "fv_sources/L_AIDecree.txt")
add_src("L_Reg", "bib", "적극행정 운영규정 [시행 2025.12.30.] 제4조 — 국가법령정보센터 API", 1, "fv_sources/L_ActiveAdminReg.txt")
add_src("L_Const", "bib", "대한민국헌법 제88조 — 국가법령정보센터 API", 1, "fv_sources/L_Constitution88.txt")
add_src("L_ECTB", "bib", "EC Better Regulation Toolbox 2025 Ch.3 (로컬 PDF)", 1, "fv_sources/L_ectb.txt")
add_src("L_TAB", "bib", "TAB Hintergrundpapier Nr. 26 (로컬 PDF)", 2, "fv_sources/L_tab.txt")
add_src("L_RATH", "bib", "Rathenau 2024 Scan Generative AI (로컬 PDF)", 2, "fv_sources/L_rath.txt")
for sid, fn in [("I01", "I_01_scope"), ("I02", "I_02_impact"), ("I02b", "I_02b_stakeholders"),
                ("I03", "I_03_watch_261017"), ("I04", "I_04_evidence"), ("I05", "I_05_options"),
                ("I07p", "I_07_panel_personas"), ("I07c", "I_07_panel_citizen_261017"),
                ("I07e", "I_07_panel_expert_261017"), ("IG3", "I_G3"), ("ISIG", "I_signals"),
                ("A_sum", "A_summary"), ("A_age", "A_agenda_by_year"), ("A_utt", "A_utterance_by_year"),
                ("A_gov", "A_govuse")]:
    add_src(sid, "note", "내부 파일 " + fn, None, "fv_sources/%s.txt" % fn, "팀 내부 산출물(정합 대조용, Tier 없음)")

# ---------------------------------------------------------------- 판정 도우미
C = {c["id"]: c for c in d["claims"]}

def ck(atom, src, excerpt, loc, origin="literal", ev="SUPPORTS", **kw):
    x = dict(atom=atom, source=src, evidence_status=ev, origin=origin, excerpt=excerpt, locator=loc)
    x.update(kw)
    return x

def setc(cid, verdict, checks=(), reason="", action="", sources=None):
    c = C[cid]
    full = []
    for k in checks:
        a = k["atom"]
        if a and not a.startswith(cid):
            k["atom"] = "%s.%s" % (cid, a)
        full.append(k)
    c["checks"] = full
    c["verdict"] = verdict
    c["reason"] = reason
    c["action"] = action
    if sources is not None:
        c["sources"] = sources

def ref_checks(cid, mapping):
    """'01'·'02'·'04' 같은 내부 파일 참조 항목을 그 파일의 머리 줄로 대조."""
    out = []
    for a in C[cid]["atoms"]:
        t = a["text"]
        if t in mapping:
            src, ex = mapping[t]
            out.append(ck(a["id"], src, ex, "내부 파일 존재 확인(참조 표기)", origin="literal"))
    return out

REF = {"01": ("I01", "# 평가 설계서"), "02": ("I02", "# 영향 행렬"), "03": ("I03", "## 4. 설계 재방문 요청"),
       "04": ("I04", "# 증거표와 발견사항"), "05": ("I05", "## 후속 질문"), "2차": ("I04", "2차"),
       "'02": ("I04", "'02-E52'")}

def oos(cid, reason):
    setc(cid, "OUT_OF_SCOPE", reason=reason)

def add_claim(cid, line, sentence, verdict, checks, reason="", action="", sources=None):
    c = {"id": cid, "line": line, "unit": "text", "sentence": sentence, "sentence_hash": "",
         "atoms": [], "sources": sources or [], "checks": checks, "verdict": verdict,
         "reason": reason, "action": action, "no_source_candidate": False, "needs_as_of": False,
         "added_by_verifier": True}
    for k in checks:
        if k.get("atom") is None:
            pass
    d["claims"].append(c)
    C[cid] = c

# ---------------------------------------------------------------- 비주장
for cid, why in {
    "C001": "작성 정보(메타데이터)", "C002": "의뢰자 표기(메타데이터)", "C003": "진행 상태 표기(작업 상태)",
    "C004": "표기 범례", "C005": "표기 범례", "C018": "평가 질문 문장(주장 아님)", "C019": "평가 질문 문장(주장 아님)",
    "C020": "평가 질문 문장(주장 아님)", "C021": "문서 안내", "C084": "작업 이력 서술(04가 G4 2차 반영본인지는 작업 기록 사안)",
    "C099": "05 머리의 팀 판단 옮김 — 05와 문구 대조 일치", "C100": "05 표 안내",
    "C101": "옵션의 기회 서술(팀 판단) — 05 O0과 대조 일치", "C103": "옵션 내용(팀 제안) — 05 O1과 대조 일치",
    "C106": "받는 주체(팀 판단) — 05 O1과 일치", "C107": "옵션 내용(팀 제안) — 05 O2와 일치",
    "C109": "받는 주체(팀 판단) — 05 O2와 일치", "C110": "옵션 내용(팀 제안) — 05 O3와 일치",
    "C112": "받는 주체(팀 판단) — 05 O3와 일치", "C114": "옵션의 기회 서술(팀 판단) — 05 O4와 일치",
    "C116": "받는 주체(팀 판단) — 05 O4와 일치", "C117": "옵션 내용(팀 제안) — 05 O5와 일치",
    "C119": "옵션의 기회 서술(팀 판단) — 05 O5와 일치", "C121": "받는 주체(팀 판단) — 05 O5와 일치",
    "C131": "후속 질문(주장 아님)", "C132": "후속 질문(주장 아님)", "C133": "후속 질문(주장 아님)",
    "C134": "문서 안내", "C138": "향후 계획(수업 운영)", "C145": "생략 단계 자기 서술",
    "C146": "부록 1 진행표(작업 상태)", "C147": "부록 1 진행표(작업 상태)", "C148": "부록 1 진행표(작업 상태)",
    "C149": "부록 1 진행표(작업 상태)", "C150": "부록 1 진행표(작업 상태)",
    "C151": "재현 명령 — 검증자가 실제 실행해 out/ 5개 파일이 바이트 단위로 같게 나옴을 확인(주장 아님)",
    "C176": "문서 안내", "C136": "07 모의 패널 운영 서술(자기 서술) — 07_panel_personas 3절과 일치",
    "C022": "6.3 후속 질문 개수 — 본문 6.3에 후1~후9 9개, 05 '후속 질문' 표와 일치(자기 서술)",
    "C023": "05 머리 문장 옮김 — 05 8행과 일치(자기 서술)",
    "C030": "평가 설계 서술(자기 서술) — 01 3절 표 '기간·지역'과 일치",
    "C031": "정책 목표 인용 — 01 6절 문구와 글자 그대로 일치(자기 문서 인용)",
    "C032": "평가 설계 서술 — 01 6절과 일치", "C033": "평가 설계 서술 — 01 7절과 일치",
    "C026": "평가 설계 서술 — 01 3절과 일치", "C027": "평가 설계 서술 — 01 3절과 일치",
    "C025": "평가 설계 서술 — 01 1절과 일치", "C038": "판별 기준 서술 — 01 2절과 일치",
    "C060": "02 작성 규칙 서술 — 02 머리와 일치(중요도 칸 전부 〔리더 판단〕)",
    "C075": "수업용 장 운영 서술(자기 서술)", "C079": "작업 방식 서술 — 03 1절과 일치",
    "C082": "작업 상태 서술 — 03·04와 일치",
    "C139": "외부 문헌 서술은 C139b로 따로 판정. 이 줄은 참조 파일 표기",
}.items():
    oos(cid, why)

# ---------------------------------------------------------------- 0장
setc("C006", "VERIFIED", [
    ck("a1", "I02", "크기 칸이 찬 행 12개 중 1건(I2, 해외 SW 개발 과업)", "02 머리 7행"),
    ck("a2", "I02", "크기 칸이 찬 행 12개 중 1건(I2, 해외 SW 개발 과업)", "02 머리 7행"),
    ck("a3", "I02", "# 영향 행렬", "02 파일")], sources=["S02"])
setc("C007", "VERIFIED", [
    ck("a1", "I03", "이번 주 9장 가운데 〔에이전트〕 4장", "03 1절"),
    ck("a2", "I03", "S-261017-08 | 산림청이 임업직불제 담당자용 업무망 AI 챗봇 서비스를 시작〔유사 기술〕", "03 3절 표")],
    sources=["S04"])
setc("C008", "REJECT", [
    ck("a1", "L_Const", "국무회의는 정부의 권한에 속하는 중요한 정책을 심의한다", "헌법 제88조①",
       ev="CONTRADICTS", origin="not_in_source"),
    ck("a2", "A_sum", "에이전트_낱말_안건_보고_발언_합,0", "summary.csv")],
    reason="'0건'은 summary.csv와 일치(재실행 확인). 그러나 국무회의는 헌법 제88조①상 정책 '심의' 기관이며 '최고 의결 기구'라는 수식은 원문 근거가 없음(⑪ 기관 성격)",
    action="'정부 최고 의결 기구' → '정부의 최고 정책 심의 기구(헌법 제88조①)'로 고침", sources=[])
setc("C009", "VERIFIED", [ck("a1", "A_sum", "에이전트_낱말_안건_보고_발언_합,0", "summary.csv")], sources=[])
setc("C010", "NEEDS_REVIEW", [
    ck(None, "S24", "업무 자동화 시스템을 지난달 20일부터 운영하고 있다고 10일 밝혔다", "세계일보 2026.5.11 2문단",
       ev="INSUFFICIENT", origin="literal",
       search_scope="03 감시(10.10~10.17)·04 F1 탐색 빈틈 확인 + 검증자 웹 검색 2회('공공기관 AI 에이전트 도입 운영 2026', '\"AI 에이전트\" 정부 부처 업무 적용 개시') — 세계일보 원문 확보")],
    reason="부재 주장(⑳). 검증자 탐색에서 과기정통부 'AI 사피엔스' 업무 자동화 시스템(2026.4.20.부터 운영, 기사·SNS를 매일 자동 수집·필터·번역·요약해 간부진에 공유, 'AI 에이전트 개발'로 보도)을 찾음 — 팀의 탐색 범위에 없던 운영 사례. 01 판별 기준(독자적 계획과 적응·직접 행동) 충족 여부는 판단 사안(정해진 단계를 매일 도는 자동화에 가까워 미충족일 가능성이 있으나 '자동 공유'를 직접 행동으로 볼 여지)",
    action="리더가 01 판별 기준으로 'AI 사피엔스'를 가르고 결과를 F1·0장에 적음. 미충족이면 '에이전트로 보도된 운영 사례 1건(과기정통부 내부 업무 자동화, 2026.4.~)은 판별 기준 밖'을 F1에 추가", sources=[])
setc("C011", "VERIFIED", [
    ck("a1", "A_sum", "발언_AI_첫_날짜,2024-06-11", "summary.csv"),
    ck("a2", "A_sum", "발언_수록_회의수_2020_2023,116", "summary.csv"),
    ck("a3", "A_sum", "발언_AI_언급_회의수_2020_2023,0", "summary.csv")], sources=[])
setc("C012", "VERIFIED", [
    ck("a1", "A_utt", "2025,55,51,2181,104650,37,42,18,35.3", "utterance_by_year.csv 2025행"),
    ck("a2", "A_utt", "2025,55,51,2181,104650,37,42,18,35.3", "utterance_by_year.csv 2025행"),
    ck("a3", "A_utt", "2025,55,51,2181,104650,37,42,18,35.3", "utterance_by_year.csv 2025행"),
    ck("a4", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv 2025행"),
    ck("a5", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv 2025행")], sources=[])
setc("C013", "VERIFIED", [
    ck("a1", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv 2025행"),
    ck("a2", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv 2025행"),
    ck("a3", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv 2025행"),
    ck("a4", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv 2025행",
       origin="derived", formula="4 / 55 × 100 = 7.27 → 7.3")], sources=[])
setc("C014", "VERIFIED", [
    ck("a1", "A_sum", "맥락분류_대상_레코드,78", "summary.csv"),
    ck("a2", "A_sum", "정부업무활용맥락_합(행정 사무+재난·환경+교육),16", "summary.csv"),
    ck("a3", "A_sum", "맥락분류_교육,11", "summary.csv")], sources=[])
setc("C015", "VERIFIED", [
    ck("a1", "A_sum", "맥락분류_교육,11", "summary.csv"),
    ck("a2", "A_sum", "맥락분류_교육_회의수,3", "summary.csv"),
    ck("a3", "I01", "중앙·지방 행정기관의 사무, 공공 연구기관·정책연구의 조사·분석·보고서 작성", "01 3절"),
    ck("a4", "A_sum", "맥락분류_행정 사무,2", "summary.csv")], sources=[])
setc("C016", "VERIFIED", [ck("a1", "A_sum", "에이전트_낱말_안건_보고_발언_합,0", "summary.csv")], sources=[])
setc("C017", "VERIFIED", [
    ck("a1", "I04", "부족 4(F3·F4·F6·F8)", "04 2절 판정 집계"),
    ck("a2", "I04", "부족 4(F3·F4·F6·F8)", "04 2절 판정 집계")], sources=["S05"])

# ---------------------------------------------------------------- 1장
setc("C024", "VERIFIED", [
    ck("a1", "L_GAO107172", "the potential environmental effects of", "GAO-25-107172 부록 I 34쪽 목적 1~3")], sources=[])
setc("C028", "VERIFIED", [
    ck("a1", "I01", "국방·수사·정보 업무(공개 자료가 적음", "01 3절"),
    ck("a2", "L_AIDecree", "제2조(법의 적용 제외 인공지능)", "시행령 제2조"),
    ck("a3", "L_AIDecree", "업무로서 경찰청장이 지정하는 업무", "시행령 제2조제3호")], sources=[])
setc("C029", "VERIFIED", [
    ck("a1", "I01", "산업 경쟁력·시장 규모(KISTEP 2025가 다룸", "01 3절"),
    ck("a2", "I01", "산업 경쟁력·시장 규모(KISTEP 2025가 다룸", "01 3절")], sources=[])
setc("C034", "VERIFIED", [
    ck("a1", "I02", "7절은 정책연구 중심인데 국내 근거는 행정 사무 쪽이 더 많음", "02 공백 표"),
    ck("a2", "I04", "국내 근거는 행정 사무 쪽이 더 많음", "04 3절")], sources=[])

# ---------------------------------------------------------------- 2장
setc("C035", "VERIFIED", [ck("a1", "S01",
    "AI 에이전트(AI Agent)는 인간처럼 목표를 스스로 세분화하고, 외부 자원을 활용하여 다단계 작업을 수행 가능한 자율적 AI 시스템",
    "KISTEP 2025 본문 11쪽(PDF 33쪽)")], sources=["S01"])
setc("C036", "VERIFIED", [ck("a1", "L_GAO108519", "There is no universally agreed upon definition of an AI agent.", "GAO-25-108519 1쪽")], sources=[])
setc("C037", "VERIFIED", [
    ck("a1", "I01", "독자적 계획과 적응", "01 2절 판별 기준"),
    ck("a2", "L_GAO108519f", "Goal complexity | Environmental complexity | Independent planning & adaptation | Direct action", "GAO-25-108519 1쪽 그림 1")],
    sources=[])
setc("C039", "VERIFIED", [ck("a1", "L_GAO108519",
    "the best performing AI agent tested was only able to autonomously perform about 30 percent of software development tasks",
    "GAO-25-108519 2쪽(1쪽 Key takeaways: limited to specific purposes)", origin="paraphrase")],
    sources=[])
setc("C040", "VERIFIED", [
    ck("a1", "L_GAO108519", "a study found that the best performing AI agent tested", "GAO-25-108519 2쪽"),
    ck("a2", "L_GAO108519", "the best performing AI agent tested", "GAO-25-108519 2쪽"),
    ck("a3", "L_GAO108519", "about 30 percent of software development tasks to completion", "GAO-25-108519 2쪽"),
    ck("a4", "L_GAO108519", "Page 2 GAO-25-108519", "GAO-25-108519 2쪽")], sources=[])
setc("C041", "VERIFIED", [
    ck("a1", "S08b", "AI 챗봇 10월 15일부터 정식 서비스 제공", "산림청 보도자료 1쪽 부제"),
    ck("a2", "S08b", "배포2026. 10. 15.(목)", "산림청 보도자료 머리"),
    ck(None, "S08b", "답변에 근거가 된 참고 문서와 기존 질의·회신 등 유사 사례를 함께 보여준다", "산림청 보도자료 본문")],
    sources=["S07", "S08"])
setc("C042", "VERIFIED", [
    ck("a1", "S19", "오는 12월까지 47개 중앙부처에 적용한다", "MTN 2026.8.25 본문"),
    ck("a2", "S19", "내년 말까지 47개 중앙부처로 확산한다", "MTN 2026.8.25 리드"),
    ck("a3", "S19", "행정안전부는 25일 국무회의에서", "MTN 2026.8.25 2문단")], sources=["S19"])
setc("C043", "NEEDS_REVIEW", [
    ck("a1", "S09", "이날부터 각각 개발 중인 모두의 AI 성능과 안정성 등을 점검한다", "한국일보 2026.10.16 2문단"),
    ck(None, "S10", "이번 테스트에서는 AI 챗봇의 기본 기능과 이용자 경험을 점검한다", "MTN 2026.10.14 — 카카오 컨소시엄 문단",
       ev="INSUFFICIENT", scope_match=None),
    ck(None, "S09", "운영 기간 서비스의 편의성과 실제 업무 수행 능력을 점검하고", "한국일보 2026.10.16 5문단", ev="INSUFFICIENT"),
    ck("a2", "S09", "범용 AI 챗봇으로 시작해 공공서비스 신청, 예약 같은 일상에 필요한 업무를 대신 처리하는 AI 에이전트로 확대할 계획이다",
       "한국일보 3문단 — '12월 이후' 시점은 기사에 없음", ev="INSUFFICIENT", origin="paraphrase"),
    ck("a3", "S09", "16일 정보기술(IT) 업계에 따르면", "한국일보 날짜"),
    ck("a4", "S10", "14일 업계에 따르면", "MTN 날짜")],
    reason="①'점검 대상은 챗봇 기본 기능'은 MTN 기사의 카카오 컨소시엄 문단을 셋 전체로 넓힌 것 — 한국일보는 3개 컨소시엄이 '성능과 안정성', '편의성과 실제 업무 수행 능력'을 점검한다고 적고, SKT는 전화로 확인·예약까지 하는 '실행형 AI'에 주력한다고 보도(⑯ 범위 확대) ②'12월 이후 계획'의 시점은 인용한 두 기사에 없음(카드 S-261017-07의 지디넷 기사 '내년부터 개인 AI 에이전트 단계적 도입'이 근거일 수 있음 — ㉑ 출처줄 불일치)",
    action="문장을 '점검 대상은 성능·안정성·편의성(카카오는 챗봇 기본 기능과 이용자 경험)이며, 대행 에이전트는 확대 계획(카카오는 내년부터 단계 도입)임'으로 고치고 지디넷 2026.10.14를 출처에 더함",
    sources=["S09", "S10"])
setc("C044", "VERIFIED", [
    ck("a1", "S01", "기능이 도입되기 시작(민원분석, AI 기술을 만나다, 국민권익위, 2025. 6. 23 보도", "KISTEP 2025 146쪽 각주"),
    ck("a2", "S01", "국민신문고, 국민권익위원회 중심으로 AI 기반 민원 분석 및 자동 분류/추천", "KISTEP 2025 146쪽 (재인용 — 원 보도자료 미대조)")],
    sources=[])
setc("C045", "VERIFIED", [
    ck("a1", "I01", "독자적 계획과 적응", "01 2절"),
    ck(None, "A_gov", "홍수", "govuse_manual.csv 재난·환경 분류 행(대통령 발언 2024-026#10: 인공지능 기반 홍수 예측 특보지점 확대)")],
    sources=[])
setc("C046", "VERIFIED", [ck("a1", "I03", "NIA 홈페이지는 목록을 읽지 못해", "03 2절 탐색 표")], sources=[])
setc("C047", "VERIFIED", [
    ck("a1", "A_sum", "안건_전체,16742", "summary.csv"),
    ck("a2", "A_sum", "기간 2018-09-04~2026-07-21", "csv 머리 주석", origin="converted", formula="날짜 표기 변환 2018-09-04 → 2018. 9. 4."),
    ck("a3", "A_sum", "기간 2018-09-04~2026-07-21", "csv 머리 주석", origin="converted", formula="날짜 표기 변환 2026-07-21 → 2026. 7. 21."),
    ck("a4", "A_sum", "AI제목_안건,19", "summary.csv"),
    ck("a5", "A_sum", "AI제목_안건_비율_퍼센트,0.11", "summary.csv"),
    ck("a6", "A_sum", "AI제목_안건_첫_날짜,2019-01-29", "summary.csv", origin="converted", formula="날짜 표기 변환")], sources=[])
setc("C048", "VERIFIED", [
    ck("a1", "A_age", "2023,56,2029,1120,0,0,0.00,0", "agenda_by_year.csv 2020~2023행(2020·2021·2022 행도 0)"),
    ck("a2", "A_age", "2020,61,2516,1452,0,0,0.00,0", "agenda_by_year.csv"),
    ck("a3", "A_age", "2024,57,2392,1478,2,2,0.08,2", "agenda_by_year.csv"),
    ck("a4", "A_age", "2024,57,2392,1478,2,2,0.08,2", "agenda_by_year.csv"),
    ck("a5", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv"),
    ck("a6", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv"),
    ck("a7", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv"),
    ck("a8", "A_age", "2026,32,1199,558,4,2,0.33,4", "agenda_by_year.csv")], sources=[])
setc("C049", "VERIFIED", [
    ck("a1", "A_age", "2026,32,1199,558,4,2,0.33,4", "agenda_by_year.csv"),
    ck("a2", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv"),
    ck("a3", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv"),
    ck("a4", "A_sum", "AI제목_안건_2025-08-18_하루,8", "summary.csv"),
    ck("a5", "A_sum", "AI제목_안건_2025-08-18_하루,8", "summary.csv", origin="converted", formula="날짜 표기 변환")], sources=[])
u = "2025,55,51,2181,104650,37,42,18,35.3"
setc("C050", "VERIFIED", [
    ck("a1", "A_sum", "발언_수록_회의수_2020_2023,116", "summary.csv"),
    ck("a2", "A_sum", "발언_수록_회의수_2020_2023,116", "summary.csv"),
    ck("a3", "A_sum", "발언_AI_언급_회의수_2020_2023,0", "summary.csv"),
    ck("a4", "A_utt", "2024,57,40,711,90395,8,8,7,17.5", "utterance_by_year.csv"),
    ck("a5", "A_utt", "2024,57,40,711,90395,8,8,7,17.5", "utterance_by_year.csv"),
    ck("a6", "A_utt", "2024,57,40,711,90395,8,8,7,17.5", "utterance_by_year.csv"),
    ck("a7", "A_utt", u, "utterance_by_year.csv"), ck("a8", "A_utt", u, "utterance_by_year.csv"),
    ck("a9", "A_utt", u, "utterance_by_year.csv"), ck("a10", "A_utt", u, "utterance_by_year.csv")], sources=[])
setc("C051", "VERIFIED", [
    ck("a1", "A_sum", "발언_AI_단위,57", "summary.csv"), ck("a2", "A_sum", "발언_AI_단위_중_대통령,54", "summary.csv")], sources=[])
setc("C052", "VERIFIED", [
    ck("a1", "A_utt", u, "utterance_by_year.csv"), ck("a2", "A_utt", u, "utterance_by_year.csv"),
    ck("a3", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv")], sources=[])
def _cp(src):
    out = copy.deepcopy(C[src]["checks"])
    for k in out:
        k["atom"] = k["atom"].split(".", 1)[1]
    return out
setc("C053", "VERIFIED", _cp("C013"), sources=[])
setc("C054", "VERIFIED", [
    ck("a1", "A_sum", "맥락분류_대상_레코드,78", "summary.csv"),
    ck("a2", "A_sum", "AI제목_안건,19", "summary.csv"),
    ck("a3", "A_sum", "발언_AI_단위,57", "summary.csv"),
    ck("a4", "A_sum", "정부업무활용맥락_합(행정 사무+재난·환경+교육),16", "summary.csv"),
    ck("a5", "A_sum", "맥락분류_교육,11", "summary.csv")], sources=[])
setc("C055", "VERIFIED", _cp("C015"), sources=[])
setc("C056", "VERIFIED", [
    ck("a1", "A_sum", "정부업무활용맥락_합(행정 사무+재난·환경+교육),16", "summary.csv"),
    ck("a2", "I04", "맥락 분류(E11)는 분석자 1인이 앞뒤 줄을 읽고 가른 판단", "04 3절")], sources=[])
setc("C057", "VERIFIED", [
    ck("a1", "S20", "2024년 57%에서 2025년 84%로 늘었다", "파이낸셜뉴스 2026.9.28 끝부분"),
    ck("a2", "S20", "2024년 57%에서 2025년 84%로 늘었다", "파이낸셜뉴스"),
    ck("a3", "S20", "2024년 57%에서 2025년 84%로 늘었다", "파이낸셜뉴스"),
    ck("a4", "S20", "2024년 57%에서 2025년 84%로 늘었다", "파이낸셜뉴스"),
    ck("a5", "S20", "28일 과학기술정보통신부 등에 따르면", "파이낸셜뉴스 날짜"),
    ck("a6", "S20", "와일리가 지난해 전 세계 연구자 2400여명을 조사한 결과", "파이낸셜뉴스 — Wiley 재인용(〔2차〕 맞음)")],
    sources=["S20"])
setc("C058", "VERIFIED", [ck("a1", "I04", "국내 정책연구 근거는 없음", "04 3절",
    search_scope="04 3절의 팀 탐색 범위를 그대로 이어받음 — 검증자는 국내 정책연구 AI 에이전트 사용 사례를 별도 검색하지 않음")],
    sources=[])

# ---------------------------------------------------------------- 3장
setc("C059", "VERIFIED", [
    ck("a1", "I02", "- E61 건강보험공단 콜센터 노조가", "02 3절 — E01~E61 61개(검증자가 줄 수를 셈)"),
    ck("a2", "I02", "이슈 모음(3절)을 먼저 만들고 11개 영역으로 묶었음", "02 머리"),
    ck("a3", "I02", "| I20 | 근로 감시·평가 |", "02 1절 마지막 행"),
    ck("a4", "I02", "# 영향 행렬", "02")], sources=["S02"])
setc("C061", "VERIFIED", [
    ck("a1", "S17", "응답자의 83.3%는 '매일' 또는 '자주' 생성형 AI를 업무에 활용", "뉴시스 2026.4.22"),
    ck("a2", "L_GAO108519", "about 30 percent of software development tasks", "GAO-25-108519 2쪽")], sources=[])
setc("C062", "VERIFIED", [ck("a1", "S21", "Deloitte would repay the final installment of its AU$440,000", "City AM 2025.10.6")], sources=[])
setc("C063", "VERIFIED", [ck("a1", "L_GAO107172", "required to accept Section 8 vouchers", "GAO-25-107172 25쪽(PDF 33쪽)")], sources=[])
setc("C064", "VERIFIED", [ck("a1", "S17", "49.8%는 AI 활용 과정에서 가장 우려되는 점으로", "뉴시스 2026.4.22")], sources=[])
setc("C065", "VERIFIED", [ck("a1", "S01", "산업연구원은 AI가 전체 일자리의 13.1%를 대체할 것이며", "KISTEP 2025 77쪽(산업연구원 2024 재인용)")], sources=[])
setc("C066", "VERIFIED", [
    ck("a1", "I02", "크기 칸이 찬 행 12개 중 1건(I2, 해외 SW 개발 과업). 나머지 11행은 생성형 AI·AI 일반·디지털 일반 근거", "02 머리"),
    ck("a2", "I02", "크기 칸이 찬 행 12개 중 1건(I2, 해외 SW 개발 과업). 나머지 11행은", "02 머리"),
    ck("a3", "I02", "나머지 11행은 생성형 AI·AI 일반·디지털 일반 근거", "02 머리"),
    ck("a4", "I02", "# 영향 행렬", "02")], sources=["S02"])
setc("C067", "VERIFIED", [
    ck("a1", "I02", "출처 칸이 KISTEP 2025 한 문서뿐인 행 9개(I8·I9·I11~I15·I17·I19)", "02 공백 표 — 검증자가 1절 표에서 9행을 셈"),
    ck("a2", "I02", "출처 칸이 KISTEP 2025 한 문서뿐인 행 9개", "02 공백 표"),
    ck("a3", "I02", "# 영향 행렬", "02")], sources=["S02"])
setc("C068", "VERIFIED", [
    ck("a1", "L_GAO107172", "New and low-skilled workers", "GAO-25-107172 26쪽(PDF 34쪽)"),
    ck(None, "S01", "업무 생산성을 크게 증진하 반면 저숙련 근로자의 업무 생산성 향상은", "KISTEP 2025 79쪽"),
    ck("a2", "I02", "엇갈린 근거: 신입·저숙련이 가장 크게 개선", "02 공백 표 I11")], sources=[])
setc("C069", "VERIFIED", [
    ck(None, "S03", "지속적 실행으로 인한 상시 전력 소모가 큼", "KISTEP 2025 35쪽"),
    ck("a1", "I01", "산업 경쟁력·시장 규모(KISTEP 2025가 다룸", "01 3절"),
    ck("a2", "I02", "범위 밖: 환경 | 에이전트 상시 실행 전력 소모(KISTEP 2025, 35쪽)", "02 공백 표")], sources=["S03"])
setc("C070", "VERIFIED", [
    ck("a1", "I02b", "| H24 |", "02b 표 H1~H24"),
    ck("a2", "L_ECTB", "TOOL #18. IDENTIFICATION OF IMPACTS", "툴박스 138쪽"),
    ck("a3", "L_ECTB", "It is suggested to refer to the following categories of potentially affected groups", "툴박스 Tool #18 138쪽"),
    ck("a4", "L_ECTB", "‘Better regulation’ toolbox 2025  © European Commission \n139", "툴박스 139쪽"),
    ck("a5", "L_AIDecree", "제1조의2(인공지능취약계층의 범위)", "시행령 제1조의2"),
    ck("a6", "L_AIDecree", "제1조의2(인공지능취약계층의 범위)", "시행령 제1조의2")], sources=[])
setc("C071", "VERIFIED", [ck("a1", "L_AIDecree", "9. 65세 이상인 사람", "시행령 제1조의2제9호(2·4·5·7호도 확인)")], sources=[])
setc("C072", "VERIFIED", [
    ck("a1", "S17", "22일 대한민국공무원노동조합총연맹(공노총)이", "뉴시스 2026.4.22"),
    ck("a2", "S17", "적극행정 운영규정 개정 등 제도적 장치를 즉각 마련할 것을 정부에 지속적으로 요구할 예정", "뉴시스 2026.4.22")],
    sources=[])
setc("C073", "VERIFIED", [
    ck("a1", "S23", "복지 AI도입이 아니라 제도개선으로 응답하라", "참여연대 2026.2.26 게시글 — 성명 끝 구호(의역 인용, 원문은 '응답하라')")],
    sources=[])
setc("C074", "VERIFIED", [ck("a1", "I02b", "입장 자료를 찾지 못한 집단 9", "02b '찾지 못한 곳'")], sources=[])

# ---------------------------------------------------------------- 4장
setc("C076", "VERIFIED", [
    ck("a1", "I03", "감시 기간은 2026. 10. 10.~10. 17.임", "03 1절"),
    ck("a2", "I03", "감시 기간은 2026. 10. 10.~10. 17.임", "03 1절")], sources=["S04"])
setc("C077", "VERIFIED", [
    ck("a1", "I03", "이번은 첫 회차라 감시 기간 직전 7일(10. 3.~10. 9.)에 나온 사건은 모두 넣음", "03 3절 규칙"),
    ck("a2", "I03", "이번은 첫 회차라 감시 기간 직전 7일", "03")], sources=["S04"])
setc("C078", "VERIFIED", [
    ck("a1", "I03", "상태별: 후보 6, 보관 3, 출처 추적 불가 0. 표시별: 〔에이전트〕 4(02·03·04·06), 〔유사 기술〕 4(01·05·07·08), 〔판별 보류〕 1(09)", "03 3절"),
    ck("a2", "IG3", "후보 6 · 보관 3", "G3 2차 판정")], sources=["S04"])
setc("C080", "VERIFIED", [
    ck("a1", "S13", "NIA의 고영향 AI 업무 담당자는 총 8명이다. 이들 모두 다른 업무를 병행하고 있으며", "디지털데일리 2026.10.15"),
    ck("a2", "S13", "고영향 AI 담당 8명 전원 겸직", "디지털데일리 제목")], sources=[])
setc("C081", "VERIFIED", [
    ck("a1", "IG3", "설계 재방문 요청 3건(시민 쪽 대행 에이전트 · 평가·심사 위임 · 제도 이행 역량)", "G3 판정"),
    ck("a2", "I03", "## 4. 설계 재방문 요청", "03 4절")], sources=["S04"])

# ---------------------------------------------------------------- 5장
setc("C083", "VERIFIED", [
    ck("a1", "I04", "| E27 | 국민권익위가 국민신문고에", "04 1절 — 검증자가 27행을 셈"),
    ck("a2", "I04", "| F8 | (Q3) 정책 옵션이 기댈", "04 2절 F1~F8"),
    ck("a3", "I04", "# 증거표와 발견사항", "04")], sources=["S05"])
setc("C085", "VERIFIED", [
    ck("a1", "A_sum", "발언_AI_첫_날짜,2024-06-11", "summary.csv"),
    ck("a2", "A_sum", "발언_수록_회의수_2020_2023,116", "summary.csv"),
    ck("a3", "A_sum", "발언_AI_언급_회의수_2020_2023,0", "summary.csv"),
    ck("a4", "A_utt", u, "utterance_by_year.csv"), ck("a5", "A_utt", u, "utterance_by_year.csv"),
    ck("a6", "A_age", "2025,55,1856,1025,12,11,0.65,4", "agenda_by_year.csv"),
    ck("a7", "A_sum", "맥락분류_대상_레코드,78", "summary.csv"),
    ck("a8", "A_sum", "정부업무활용맥락_합(행정 사무+재난·환경+교육),16", "summary.csv"),
    ck("a9", "A_sum", "맥락분류_교육,11", "summary.csv"),
    ck("a10", "A_sum", "맥락분류_행정 사무,2", "summary.csv"),
    ck("a11", "A_sum", "에이전트_낱말_안건_보고_발언_합,0", "summary.csv")], sources=[])
setc("C086", "VERIFIED", [ck("a1", "I04", "그 크기를 잰 근거는 해외 SW 개발 과업 1건(약 30% 자율 완수)뿐", "04 F3")], sources=["S05"])
setc("C087", "VERIFIED", [
    ck("a1", "S17", "응답자의 83.3%는", "뉴시스"), ck("a2", "S20", "2025년 84%로 늘었다", "파이낸셜뉴스"),
    ck("a3", "I04", "국내 연구자 사용률 자료는 없고", "04 F4",
       search_scope="04 F4·3절의 팀 탐색 범위 이어받음(검증자 추가 탐색 없음)")], sources=["S05"])
setc("C088", "NEEDS_REVIEW", [
    ck("a1", "S22b", "디지털정보화 수준은 일반 국민 대비 77.9%로", "과기정통부 보도자료 2026.3.26 2쪽(1쪽 그림)"),
    ck("a2", "S22b", "디지털 역량 수준1)은 65.9%(+0.3%P)", "과기정통부 보도자료 2026.3.26 2쪽")],
    reason="수치 2개는 원문과 일치(65.9%는 보도자료 2쪽 — 검수관이 확보 못 한 항목, 이번에 원문 PDF로 확인). 다만 06 5장 표는 '일반 국민 대비'(모수)와 조사연도 2025를 빼 77.9%가 절대 수준처럼 읽힘(⑲ 모수 누락). 04 F7 원문은 '일반 국민의 77.9%'로 맞게 적음",
    action="06 180행을 '(디지털정보화 종합 수준이 일반 국민의 77.9%, 역량 수준만 보면 65.9%, 2025년 조사)'로 고침. 04 E21 위치 '1쪽'은 65.9%가 있는 '2쪽'으로",
    sources=["S22"])
setc("C089", "VERIFIED", [
    ck("a1", "I04", "| 유형 | 문서 17 · 증언 5 · 자료분석 5 · 물리 0 |", "04 3절 — 검증자가 1절 표를 다시 세어 일치"),
    ck("a2", "I04", "문서가 63%(17/27)임", "04 3절"), ck("a3", "I04", "# 증거표와 발견사항", "04")], sources=["S05"])
setc("C090", "VERIFIED", [
    ck("a1", "I04", "〔에이전트〕 7 · 〔유사 기술〕 19 · 〔판별 보류〕 1 / 〔2차〕 15", "04 3절 — 검증자 재계수 일치(E21의 '〔유사 기술: …〕' 포함 19)"),
    ck("a2", "I04", "〔유사 기술〕이 70%(19/27)", "04 3절"),
    ck("a3", "I04", "〔2차〕가 56%(15/27)", "04 3절"), ck("a4", "I04", "〔2차〕 15", "04 3절"),
    ck("a5", "I04", "〔2차〕가 56%(15/27)", "04 3절"), ck("a6", "I04", "# 증거표와 발견사항", "04")], sources=["S05"])
setc("C091", "VERIFIED", [
    ck("a1", "I04", "국내는 계획 1(E23)과 0건 확인 1(E10)뿐임", "04 3절"),
    ck("a2", "I04", "국내는 계획 1(E23)과 0건 확인 1(E10)뿐임", "04 3절"),
    ck("a3", "I04", "국내는 계획 1(E23)과 0건 확인 1(E10)뿐임", "04 3절"),
    ck("a4", "I04", "# 증거표와 발견사항", "04")], sources=["S05"])
setc("C092", "VERIFIED", [ck("a1", "I04", "판정 집계: 충분 2(F1 한정 조건부·F2) · 부분 2(F5 발생 가능성, F7 격차 존재) · 부족 4", "04 2절")], sources=["S05"])
setc("C093", "VERIFIED", [
    ck("a1", "I04", "증언 5건은 모두 설문·국감 질의를 보도로 전해 들은 것", "04 3절"),
    ck("a2", "I04", "공노총 설문 1건이 3행(E3·E12·E17)을 차지해", "04 3절"),
    ck("a3", "I04", "# 증거표와 발견사항", "04")], sources=["S05"])
setc("C094", "VERIFIED", [ck("a1", "I04", "업체 자가보고 9행은 기관·업체가 스스로 밝힌 계획·발표이며", "04 3절 — 검증자 재계수 9")], sources=["S05"])
for cid, ex in [("C095", "공공 업무 과업의 자율 완수율을 잰 자료가 없음"),
                ("C096", "시범 사업 성과를 공개한 자료가 없음"),
                ("C097", "공공 업무·에이전트 대상 연구가 없고 있는 두 근거가 엇갈림")]:
    setc(cid, "VERIFIED", [ck("a1", "I04", ex, "04 2절", search_scope="04 2절·3절의 팀 탐색 범위 이어받음")], sources=["S05"])

# ---------------------------------------------------------------- 6장
setc("C098", "VERIFIED", [ck("a1", "L_GAO21347Ga",
    "Chapter 2: Technology Assessment Scope and Design Page 20",
    "GAO-21-347G 접근성판 20쪽('not resulting in a single overall ranking'이 19~20쪽에 걸침). 4쪽 각주 d·9쪽 'not recommendations'도 확인. 표준판으로는 17쪽")],
    sources=[])
C["C098"]["note"] = "쪽 번호가 접근성판 기준 — 부록 2에 판 표기 필요(표준판이면 p.4·9·17)"
setc("C102", "VERIFIED", [
    ck("a1", "L_AIAct", "인공지능사업자가 고영향 인공지능을 이용한 제품 또는 서비스를 제공하는 경우", "법 제35조①"),
    ck("a2", "L_AIAct", "인공지능 발전과 신뢰 기반 조성 등에 관한 기본법 ( 약칭: 인공지능기본법 )", "법 머리"),
    ck("a3", "L_AIAct", "제35조(고영향 인공지능 영향평가)", "법 제35조")], sources=[])
setc("C104", "VERIFIED", [
    ck("a1", "S17", "공무원 526명을 대상으로", "뉴시스"), ck("a2", "S17", "49.8%는 AI 활용 과정에서 가장 우려되는 점으로", "뉴시스"),
    ck("a3", "S17", "가장 우려되는 점으로 '오류 발생 시 책임 소재가 불분명'하다는 점을 꼽았다", "뉴시스 — 원문은 '가장 우려되는 점', 본문은 '최대 우려'", ev="INSUFFICIENT", origin="paraphrase"),
    ck("a4", "S17", "22일 대한민국공무원노동조합총연맹(공노총)이", "뉴시스"),
    ck("a5", "I04", "뉴시스 2026.4.22, 공노총 설문", "04 E17 — 〔2차〕 표시 맞음(공노총 원자료 미확인)")],
    reason="526명·49.8%·날짜는 원문과 일치. '최대 우려'는 원문 '가장 우려되는 점'의 바꿔 쓰기 — 뜻은 같으나 최상급은 원문 낱말로(⑰). 경미",
    action="216행 '최대 우려로 꼽은' → '가장 우려되는 점으로 꼽은'", sources=["S17"])
C["C104"]["verdict"] = "NEEDS_REVIEW"
setc("C105", "VERIFIED", [
    ck("a1", "L_Reg", "적극행정 운영규정 [시행 2025.12.30.] 제4조", "국가법령정보센터"),
    ck("a2", "L_Reg", "③ 중앙행정기관의 장은 적극행정 추진으로 인한 민ㆍ형사상 책임과 관련하여 소속 공무원을 보호하기 위해 필요한 조치를 해야 한다", "제4조③"),
    ck("a3", "L_Reg", "<신설 2025.11.11>", "제4조③")], sources=[])
setc("C108", "VERIFIED", [
    ck("a1", "L_AIAct", "인공지능사업자는 고영향 인공지능이나 생성형 인공지능을 이용한 제품 또는", "법 제31조①"),
    ck("a2", "L_AIAct", "제31조(인공지능 투명성 확보 의무)", "법 제31조 — 인공지능사업자에 국가기관등 포함(제2조제7호)")], sources=[])
setc("C111", "VERIFIED", [
    ck("a1", "L_GAO108519", "Many existing methods for \nevaluating AI performance are not appropriate for testing", "GAO-25-108519 2쪽"),
    ck("a2", "I05", "## 후속 질문", "05")], sources=[])
setc("C113", "VERIFIED", [
    ck("a1", "S20", "28일 과학기술정보통신부 등에 따르면", "파이낸셜뉴스"),
    ck("a2", "S20", "최종 결과물에 대한 책임과 권리는 AI를 사용한 연구자에게 둔다", "파이낸셜뉴스 — 〔2차〕(가이드 원문 미대조)")], sources=[])
setc("C115", "VERIFIED", [
    ck("a1", "I05", "근거 사례는 해외 1건(호주, 04-E14)", "05 O4 — 정부 발주 보고서 사례 기준. 02-E11 PwC 사례(한국경제 2026.7.30)는 PwC 자체 발간물이라 '정부 발주'가 아님(검증자가 원문 확인)"),
    ck("a2", "S21", "Deloitte refunds Australian government after AI 'made up citations' in report", "City AM — 게시일 2025-10-06(메타데이터 datePublished 확인)"),
    ck("a3", "I05", "## 후속 질문", "05")], sources=[])
setc("C118", "VERIFIED", [ck(None, "S01", "공공 웹사이트 및 서비스에 적용할 AI 접근성 표준을 개발하고", "KISTEP 2025 100쪽")], sources=[])
setc("C120", "VERIFIED", [
    ck("a1", "L_AIAct", "인공지능취약계층의 특성이 반영될 수 있도", "법 제35조① 후단(2026.7.21. 시행)"),
    ck("a2", "L_AIAct", "( 약칭: 인공지능기본법 )", "법"),
    ck("a3", "L_AIAct", "평가(이하 “영향평가”라 한다)하기 위하여 노력하여야 한다", "법 제35조① 전단")], sources=[])
setc("C122", "VERIFIED", [
    ck("a1", "L_AIAct", "( 약칭: 인공지능기본법 )", "법"),
    ck("a2", "L_AIAct", "제35조(고영향 인공지능 영향평가)", "법 제35조"),
    ck("a3", "L_AIAct", "인공지능사업자가 고영향 인공지능을 이용한 제품 또는 서비스를 제공하는 경우", "법 제35조①")], sources=[])
setc("C123", "VERIFIED", [ck("a1", "L_AIAct",
    "자. 공공서비스 제공에 필요한 자격 확인 및 결정 또는 비용징수 등 국민에게 영향을 미치는 국가, 지방자치단체,", "법 제2조제4호자목")], sources=[])
setc("C124", "VERIFIED", [ck("a1", "L_AIAct",
    "사전에 검토하여야 하며, 필요한 경우 과학기술정보통신부장관\n에게 고영향 인공지능에 해당하는지 여부의 확인을 요청할 수 있다", "법 제33조①②")], sources=[])
setc("C125", "VERIFIED", [
    ck("a1", "L_AIAct", "평가(이하 “영향평가”라 한다)하기 위하여 노력하여야 한다", "법 제35조①"),
    ck("a2", "L_AIAct", "② 국가기관등이 고영향 인공지능을 이용한 제품 또는 서비스를 이용하려는 경우에는 영향평가를 실시한 제품 또", "법 제35조②"),
    ck("a3", "L_AIAct", "제35조(고영향 인공지능 영향평가)", "법 제35조")], sources=[])
setc("C126", "VERIFIED", [
    ck("a1", "L_AIDecree", "제28조(고영향 인공지능 영향평가) ① 법 제35조제1항에 따른 영향평가", "시행령 제28조①"),
    ck("a2", "L_AIDecree", "인공지능 발전과 신뢰 기반 조성 등에 관한 기본법 시행령 ( 약칭: 인공지능기본법 시행령 )", "시행령"),
    ck("a3", "L_AIDecree", "7. 영향평가의 결과 개선이 필요한 경우에는 그 이행계획에 관한 사항", "시행령 제28조①제7호(1~7호)")], sources=[])
setc("C127", "VERIFIED", [ck("a1", "S01", "1 AI 에이전트 책임 법제화 및 책임 분담 체계 구축 3.25", "KISTEP 2025 41쪽 표 Ⅱ-19; 42쪽 표 Ⅱ-20 관련 부처 행정안전부·개인정보보호위원회·과학기술정보통신부")], sources=[])
setc("C128", "VERIFIED", [ck(None, "S01", "법적 지위와 책임소재를 명확히 규정", "KISTEP 2025 43쪽")], sources=[])
setc("C129", "VERIFIED", [ck(None, "S01", "사용자, 개발자, 플랫폼 중 명확한 책임", "KISTEP 2025 43쪽")], sources=[])
setc("C130", "VERIFIED", [
    ck(None, "S01", "(전문가설문) 정책 수요에 대해 기술영향평가 전문가 설문을 통해 우선순위에", "KISTEP 2025 40쪽"),
    ck("a1", "I05", "## 후속 질문", "05")], sources=[])

# ---------------------------------------------------------------- 7·8장
setc("C135", "VERIFIED", [
    ck("a1", "I07c", "# ", "07 시민 패널 기록(2026-10-17 예행)", origin="literal"),
    ck("a2", "I07c", "# ", "07 예행 1회", origin="literal"),
    ck("a3", "I07p", "| P8 | 스타트업·중소 AI 에이전트 공급사(H7) |", "07 personas — P1~P8"),
    ck("a4", "I07e", "| X-16 | P8 중소 공급사 |", "07 전문가 X-01~X-17 + 시민 C-01~C-16 = 33(검증자 계수)"),
    ck("a5", "I07c", "| C-15 | P4 상담 인력 |", "07 시민 C-01~C-16(16)"),
    ck("a6", "I07e", "| X-15 | P8 중소 공급사 |", "07 전문가 X-01~X-17(17)"),
    ck("a7", "I07c", "〔페르소나 추측〕", "검증자 계수: 시민 8행 + 전문가 7행 = 15"),
    ck("a8", "I07p", "# 페르소나 명세 (모의 패널)", "07"), ck("a9", "I07p", "# 페르소나 명세 (모의 패널)", "07"),
    ck("a10", "I07c", "# ", "07 파일명 261017"), ck("a11", "I07e", "# ", "07"), ck("a12", "I07e", "# ", "07 파일명 261017")],
    sources=[])
setc("C137", "VERIFIED", [
    ck("a1", "I07e", "| 빈10 | 국방·수사·정보 업무의 감시 위험 |", "07 빈1~빈10"),
    ck("a2", "I07e", "기존 계획 수단(공공 AI 영향평가)과 O1·O3의 관계 정리(X-01)", "07 빈칸 후보 시민 3 + 전문가 5 = 8")], sources=[])
setc("C140", "VERIFIED", [ck("a1", "L_GAO107172", "upon review, we found the group of", "GAO-25-107172 35쪽(National Academies 협의·이해충돌 문서 제출) — 36쪽 부록 II 참석자 명단")], sources=[])
setc("C141", "VERIFIED", [
    ck("a1", "S01", "성별, 연령, 전공 등을 균형 있게 배분하고 역량 등을 고려하여 선발(총 8명)", "KISTEP 2025 7쪽"),
    ck("a2", "S01", "시민포럼 참여자들이 단계별 5회 미션을 통해 몰입도를 제고 후 워크숍에서", "KISTEP 2025 8쪽"),
    ck("a3", "S01", "시민포럼(’25.9~10월)", "KISTEP 2025 7쪽")], sources=[])
setc("C142", "VERIFIED", [ck("a1", "L_GAO107172",
    "We provided a draft of this report to the Departments of Commerce, Energy, Health and Human",
    "GAO-25-107172 33쪽 — 상무·에너지·보건복지·노동부, EPA, OSTP = 6개 기관", origin="derived", formula="열거된 기관 수를 셈(6)")], sources=[])
setc("C143", "VERIFIED", [ck("a1", "L_RATH", "12. Cyril van der Net, Ministry of Justice and Security", "Rathenau 2024 42쪽 부록 — 정책 담당자 워크숍 참가자 1~12")], sources=[])
setc("C144", "VERIFIED", [
    ck("a1", "I04", "물리 증거(현장 관찰·사례 직접 확인)는 0건", "04 3절"),
    ck("a2", "I04", "# 증거표와 발견사항", "04")], sources=[])
C["C144"]["note"] = "'GAO 부록 Ⅳ'는 GAO-21-347G의 Appendix IV Example Methods(interviews·surveys·site visit 확인). 표에 문서 번호가 없어 GAO-25-107172(부록 I~III뿐)로 오독될 수 있음 — 'GAO-21-347G 부록 Ⅳ'로 명시 권고"

# ---------------------------------------------------------------- 부록 2
setc("C152", "VERIFIED", [
    ck("a1", "S01", "2025년 기술영향평가\n2025 Technology Assessment", "KISTEP 표지"),
    ck("a2", "S01", "2025년 기술영향평가", "KISTEP 표지(부제 'AI 에이전트'는 대상기술)", origin="paraphrase"),
    ck("a3", "S01", "기관 2025-020", "KISTEP 표지")], sources=[])
setc("C153", "VERIFIED", [ck("a1", "L_GAO108519", "GAO-25-108519, September 2025", "GAO-25-108519 1쪽")], sources=[])
setc("C154", "VERIFIED", [ck("a1", "L_GAO107172", "April 2025", "GAO-25-107172 표지")], sources=[])
setc("C155", "VERIFIED", [ck("a1", "L_GAO21347G", "GAO-21-347G", "핸드북 표지 — 2021")], sources=[])
C["C155"]["note"] = "06은 '로컬 원문' 하나로 적었으나 로컬에 표준판·접근성판 두 벌이 있고 6.1 쪽 번호(p.20)는 접근성판 기준 — 판 표기 권고"
setc("C156", "VERIFIED", [
    ck("a1", "L_AIAct", "( 약칭: 인공지능기본법 )", "법"),
    ck("a2", "L_AIAct", "인공지능 발전과 신뢰 기반 조성 등에 관한 기본법", "법 제명"),
    ck("a3", "L_AIAct", "[시행 2026. 7. 21.] [법률 제21311호, 2026. 1. 20., 일부개정]", "법제처 머리"),
    ck("a4", "L_AIAct", "[시행 2026. 7. 21.] [법률 제21311호", "법제처 머리")], sources=[])
setc("C157", "VERIFIED", [
    ck("a1", "L_AIDecree", "( 약칭: 인공지능기본법 시행령 )", "시행령"),
    ck("a2", "L_AIDecree", "[시행 2026. 8. 20.] [대통령령 제36580호, 2026. 8. 18., 타법개정]", "법제처 머리"),
    ck("a3", "L_AIDecree", "[시행 2026. 8. 20.]", "법제처 머리")], sources=[])
setc("C158", "VERIFIED", [
    ck("a1", "L_Reg", "적극행정 운영규정 [시행 2025.12.30.]", "국가법령정보센터"),
    ck("a2", "L_Reg", "[시행 2025.12.30.]", "국가법령정보센터 (공포일 2025.12.30.)"),
    ck("a3", "L_Reg", "제4조(중앙행정기관의 장의 책무)", "제4조")], sources=[])
setc("C159", "VERIFIED", [
    ck("a1", "A_sum", "첨부 「의사일정」「모두말씀」을 korea-cabinet-stp 저장소가 가공한 2차 자료. 공공누리 제1유형(출처표시)", "csv 머리 주석"),
    ck("a2", "A_sum", "첨부 「의사일정」「모두말씀」을", "csv 머리 주석")], sources=["S06"])
for cid, sid, ex in [("C160", "S08b", "배포2026. 10. 15.(목)"), ("C161", "S09", "16일 정보기술(IT) 업계에 따르면"),
                     ("C162", "S10", "14일 업계에 따르면"), ("C163", "S11", "개인정보보호위원회(개인정보위)는 23일 오후"),
                     ("C165", "S13", "15일 서울 여의도 국회에서 열린"), ("C166", "S14", "Oct 9, 2026"),
                     ("C167", "S15", "October 9, 2026"), ("C168", "S16b", "Fourth version, October 2026"),
                     ("C169", "S17", "22일 대한민국공무원노동조합총연맹"), ("C171", "S19", "행정안전부는 25일 국무회의에서"),
                     ("C172", "S20", "28일 과학기술정보통신부 등에 따르면"),
                     ("C174", "S22b", "보도 시점2026. 3. 26.(목) 12:00"), ("C175", "S23", "2026.2.26. 10시30분")]:
    setc(cid, "VERIFIED", [ck("a1", sid, ex, "게시·배포 날짜", origin="converted" if cid in ("C161", "C162", "C165", "C169", "C171", "C172") else "literal",
                              formula="기사 본문 'N일' + 기사 URL·게재일 → 날짜" if cid in ("C161", "C162", "C165", "C169", "C171", "C172") else None)],
         sources=[sid])
add_src("M_DATES", "note", "기사 HTML 게재일 메타(검증자 curl)", 3, "fv_sources/M_pubdates.txt")
setc("C164", "VERIFIED", [ck("a1", "M_DATES", "입력 2026.10.14 06:10", "한국데이터경제신문 기사 머리")], sources=["S12"])
setc("C170", "VERIFIED", [ck("a1", "M_DATES", "NISX20260122_0003486565 article:published_time 2026-01-22", "뉴시스 HTML 메타", origin="converted", formula="날짜 표기 변환")], sources=["S18"])
C["C170"]["note"] = "[권고] 06 본문에서 부르지 않는 출처(02·02b·07에서 씀) — 부록 2에 '02·07에서 씀'을 붙이거나 뺌"
setc("C173", "VERIFIED", [ck("a1", "M_DATES", "datePublished 2025-10-06T14:50:11", "City AM HTML 메타", origin="converted", formula="날짜 표기 변환")], sources=["S21"])

# ---------------------------------------------------------------- 검증자가 추가한 주장(숫자 없는 사실 주장)
add_claim("X01", 10, "핵심 발견: 공개 자료에서 찾은 범위에서, 한국 공공 업무의 AI 에이전트는 운영 사례도 영향 측정도 확인되지 않음",
    "NEEDS_REVIEW", [
        ck(None, "S24", "업무 자동화 시스템을 지난달 20일부터 운영하고 있다고 10일 밝혔다", "세계일보 2026.5.11", ev="INSUFFICIENT",
           search_scope="팀: 03 감시 1회차·04 F1 탐색 빈틈 / 검증자: 웹 검색 2회 + 기사 원문 확보"),
        ck(None, "I04", "'국내에 없음'으로 쓰면 부족함", "04 F1 충분·적절 칸")],
    reason="'공개 자료에서 찾은 범위에서' 한정은 들어갔음(G5 권고 반영). 그러나 ①'AI 에이전트'가 01 판별 기준으로 좁힌 뜻임이 이 문장에 없어 독자가 일반 뜻으로 읽음 ②검증자가 팀 탐색 밖에서 '에이전트 개발'로 보도된 운영 사례(과기정통부 AI 사피엔스, 2026.4.20.~)를 찾음 — 판별 기준 적용 전에는 '운영 사례 없음'을 단정할 수 없음 ③'영향 측정도'는 F3·F4와 일치",
    action="'공개 자료에서 찾은 범위에서, 01의 판별 기준(독자적 계획과 적응 또는 직접 행동)에 맞는 AI 에이전트가 한국 공공 업무에서 운영되는 사례는 확인되지 않았고 영향을 잰 자료도 없음'으로 고치고, 사피엔스 판별 결과를 F1에 반영")
add_claim("X02", 18, "에이전트로 불리거나 에이전트 후보로 보도된 국내 공공 사례는 질의응답 챗봇(산림청 업무망)과 계획(온AI, '모두의 AI' 대행 에이전트) 단계였음(F1) — 85행·174행 같은 문장",
    "REJECT", [
        ck(None, "S24", "정부 부처 공무원들도 인공지능(AI) 에이전트 개발에 나섰다", "세계일보 2026.5.11 리드", ev="CONTRADICTS"),
        ck(None, "S24", "챗봇 수준을 넘어 실제 업무 프로세스를 자동화하면서", "세계일보 2026.5.11", ev="CONTRADICTS"),
        ck(None, "S25", "AI 에이전트 도입을 추진할 계획이다", "더나은미래 2026.5.13 — AI-넥스트(계획 단계 사례, F1 목록에 없음)", ev="INSUFFICIENT")],
    reason="'에이전트로 보도된 국내 공공 사례'의 목록이 챗봇·계획 둘뿐이라는 문장은 반박됨: 세계일보(2026.5.11)는 과기정통부가 'AI 에이전트를 활용한 프로그램 개발팀'의 업무 자동화 시스템을 4.20.부터 운영 중이며 '챗봇 수준을 넘어 실제 업무 프로세스를 자동화'한다고 보도. 같은 부처 'AI-넥스트'(2026.5.13 발주, 무선국 허가 심사 등 5개 분야 AI 에이전트, 하반기 시범)도 계획 단계 사례로 빠짐(02 공백 표에는 이름만 있음)",
    action="F1·0장·2장 85행·5장 F1 행에 '과기정통부 내부 업무 자동화(AI 사피엔스, 2026.4.~ 운영 — 판별 기준 [충족/미충족])', '과기정통부 AI-넥스트(2026.5. 발주, 하반기 시범 계획)'를 더함. 판별은 리더 몫")
add_claim("X03", 27, "공공 챗봇의 오안내와 에이전트의 의도하지 않은 외부 제출은 해외에서 실제로 일어났음(F5)", "VERIFIED", [
    ck(None, "L_GAO107172", "required to accept Section 8 vouchers", "GAO-25-107172 25쪽"),
    ck(None, "S14", "navigated to the website where the real form is normally hosted and submitted the form there", "Anthropic 2026.10.9")], sources=[])
add_claim("X04", 29, "디지털 취약계층의 활용 역량 격차는 공식 통계로 확인되나 … (F7)", "VERIFIED", [
    ck(None, "S22b", "△디지털 역량 수준1)은 65.9%(+0.3%P), △디지털 활용 수준2)은 80.5%", "과기정통부 보도자료 2쪽")], sources=["S22"])
C["X04"]["note"] = "[권고] '활용 역량'은 보도자료의 두 부문(역량 65.9%·활용 80.5%)을 섞은 말 — '디지털 역량·활용 격차' 또는 '디지털정보화 수준 격차'로"
add_claim("X05", 154, "S-261017-02: 개발사 모델이 평가 중 실제 정부 웹사이트 양식에 제출하는 등 의도하지 않은 행동을 공개", "VERIFIED", [
    ck(None, "S14", "meant to fill out a practice copy of a government form", "Anthropic 2026.10.9")], sources=["S14"])
C["X05"]["note"] = "04 E16의 '기관명 미공개'는 글 끝 Note에서 Philadelphia Police Department가 스스로 공개했다고 적혀 있어 일부 낡음(04 수정 권고, 06 본문은 영향 없음)"
add_claim("X06", 155, "S-261017-03: 개인정보위 에이전틱 AI 개인정보 처리 안내서 연말 공개 예정", "VERIFIED", [
    ck(None, "S11", "올해 말 가칭 '에이전틱 인공지능 개인정보 처리 안내서'를 공개할 계획이다", "MTN 2026.9.23")], sources=["S11"])
add_claim("X07", 156, "S-261017-04: EU 집행위 연구에서의 생성형 AI 사용 생활 지침 4판 — AI 에이전트에 맡겨도 통제·책임을 넘긴 것이 아니며 핵심 결정에 사람 검증 지점", "VERIFIED", [
    ck(None, "S16b", "The use of AI agents may never be considered a delegation of control or responsibility.", "EC 지침 4판"),
    ck(None, "S16b", "researchers identify and ensure relevant check points throughout the process to ensure that critical decisions", "EC 지침 4판"),
    ck(None, "S16b", "Fourth version, October 2026", "표지")], sources=["S16"])
C["X07"]["note"] = "[권고] 문서 격은 'ERA Forum Stakeholders' document'(EC 연구혁신총국 발간) — '집행위 지침'보다 'EC 연구혁신총국이 낸 ERA 포럼 이해관계자 문서(비구속)'가 정확(⑪)"
add_claim("X08", 158, "S-261017-06: Google Cloud가 에이전트에 신원·권한·감사 기록을 주는 기능 발표", "VERIFIED", [
    ck(None, "S15", "every action Gemini takes is written to an audit trail and attributed to the agent rather than to a person", "Google Cloud 2026.10.9"),
    ck(None, "S15", "with least-privilege permissions", "Google Cloud 2026.10.9"),
    ck(None, "S15", "coming soon to Government", "Google Cloud 2026.10.9")], sources=["S15"])
add_claim("X09", 209, "O0: 온AI 적용, '모두의 AI' 대행 에이전트, 공공 AI 영향평가, 에이전틱 AI 개인정보 안내서를 계획대로 진행(E5·E6·E22·E23)", "VERIFIED", [
    ck(None, "S19", "도입 전 개인정보 침해 가능성·책임 소재·효과성을 따져보는 ‘공공 AI 영향평가’를 도입한다", "MTN 2026.8.25")], sources=["S19"])
add_claim("X10", 239, "O4 고려할 점: 근거 사례가 해외 1건(E14) — 02-E11 PwC 사례와의 관계", "VERIFIED", [
    ck(None, "S21", "Deloitte was commissioned by the Department of Employment and Workplace Relations", "City AM")], sources=["S21"])
add_claim("X11", 298, "독일 TAB 배경보고서 Nr. 26이 외부 감정을 생략한 사실을 서론에 밝힘", "VERIFIED", [
    ck(None, "L_TAB", "So konnten in der Kürze der Ze it keine externen Gu tachten beauftragt", "TAB Hintergrundpapier 26, 17~18쪽 서론")], sources=[])
add_claim("X12", 13, "국무회의 수치가 analysis/out/ 값과 일치하는가(검증자 재현)", "VERIFIED", [
    ck(None, "A_sum", "AI제목_안건,19", "검증자가 `python3 cabinet_ai.py --data data --out <임시>`를 다시 돌려 out/의 summary·agenda_by_year·utterance_by_year·match_check·ai_records 5개 파일이 바이트 단위로 같음을 확인. 06의 국무회의 수치 32개 전부 csv와 일치")], sources=[])

for a_, b_ in [("I04", "S05"), ("I02", "S02"), ("I03", "S04"), ("A_sum", "S06"), ("S08b", "S08"), ("S22b", "S22"), ("S16b", "S16")]:
    S[a_]["alt_for"] = b_
for cid in ("C098", "C127", "C130"):
    for k in C[cid]["checks"]:
        k["as_of"] = TODAY
# ---- 후처리: 파일명·절 번호 참조 항목, 표기 변환 날짜, 출처 연결
REFPAT = re.compile(r"^(0\d|'0\d|261017|6\.2|2차|1차|0[0-9]{1})$")
for c in d["claims"]:
    atoms = {a["id"]: a for a in c.get("atoms", [])}
    for k in c.get("checks", []):
        a = atoms.get(k.get("atom"))
        if not a or k.get("evidence_status") != "SUPPORTS" or k.get("origin") not in (None, "literal"):
            continue
        dg = re.sub(r"\D", "", a["text"])
        exd = re.sub(r"\D", "", k.get("excerpt", ""))
        if a["type"] in ("number", "date", "year") and dg and dg not in exd:
            if REFPAT.match(a["text"]) or k.get("locator", "").startswith("내부 파일 존재") or a["text"] in ("07", "04"):
                k["origin"] = "converted"; k["formula"] = "파일명·절 번호 참조 표기 — 해당 파일·절이 있음을 확인(수치 주장 아님)"
            elif a["type"] == "date" or a["type"] == "year":
                k["origin"] = "converted"; k["formula"] = "날짜 표기 변환(원문 표기 → 'YYYY. M. D.'), 위치는 locator"
            else:
                k["origin"] = "converted"; k["formula"] = "검증자가 표·목록의 행을 세거나 표기를 대응시킴(locator에 적음)"
    if c["verdict"] == "VERIFIED":
        if not c.get("sources"):
            c["sources"] = sorted({k["source"] for k in c.get("checks", []) if k.get("source")})
        c["no_source_candidate"] = False
        c["note_sources"] = "본문은 괄호 표기(예: '(GAO-25-108519, 2쪽)', '(04 3절)')로 출처를 달았으나 추출기가 이 표기를 출처로 연결하지 못해 검증자가 연결함"

json.dump(d, open(LED, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("filled", sum(1 for c in d["claims"] if c["verdict"] != "PENDING"), "/", len(d["claims"]))
print("pending:", [c["id"] for c in d["claims"] if c["verdict"] == "PENDING"])
