"""Cross-check the internal assessment record. Never print consultation content."""
from datetime import date
import re


def validate(root, report, read, table_with, sections, empty):
    def error(where, message):
        report.add('필수', '인계', where, message)

    def document(name):
        file = root / name
        if not file.is_file() or not read(file).strip():
            error(name, '파일 누락 또는 빈 파일')
            return ''
        return read(file)

    def records(name, *columns):
        head, rows = table_with(document(name), *columns)
        if not rows or not set(columns).issubset(head):
            error(name, '표 또는 필수 열 누락')
            return []
        return rows

    def tokens(text, letters):
        return set(re.findall(r'(?<![A-Za-z0-9])[' + letters + r']\d+(?![A-Za-z0-9])', text))

    def links(where, value, letters, valid):
        ids = tokens(value, letters)
        if not ids or ids - valid:
            error(where, '연결 번호 누락 또는 미등록 번호 ' + ', '.join(sorted(ids - valid)))

    def register(row, prefix, seen):
        key = row['번호']
        if not re.fullmatch(prefix + r'\d+', key) or key in seen:
            error(prefix, '번호 형식 오류 또는 중복')
        seen.add(key)

    document('00_request.md')
    for i in range(1, 7):
        decisions = sorted((root / 'gates').glob(f'G{i}_*.md'))
        status = re.findall(r'^# G' + str(i) + r'\s*[-—·:]\s*(진행|보류)\s*$',
                            read(decisions[-1]), re.M) if decisions else []
        if not status or status[-1] != '진행':
            error(f'G{i}', '최근 검토 판정서 누락 또는 진행 미확인')
    body = sections(document('06_report.md'))
    chapters = {}
    for i in range(9):
        matches = [v for k, v in body.items() if k.startswith(str(i) + '.')]
        if len(matches) != 1 or empty(matches[0]):
            error('06_report.md', f'{i}장 누락·중복 또는 본문 없음')
        chapters[i] = matches[0] if matches else ''
    actual = re.search(r'^### 7\.1 실제 검토[^\n]*\n(.*?)(?=^### |\Z)', chapters[7], re.M | re.S)
    if not actual:
        error('06_report.md', '7.1 실제 검토 절이 없음')
    if re.search(r'모의 패널|모의 검토|페르소나|07_panel_', chapters[0]):
        error('06_report.md', '요약에 모의 검토가 포함됨')

    defined = set()
    for name, prefix, field in [
        ('01_scope.md', 'Q', '질문'), ('02_impact.md', 'I', '영향 영역'),
        ('04_evidence.md', 'E', '내용'), ('04_evidence.md', 'F', '발견사항'),
        ('05_options.md', 'O', '옵션')
    ]:
        for row in records(name, '번호', field):
            if empty(row[field]):
                continue
            register(row, prefix, defined)
            if prefix == 'E':
                links(row['번호'], row.get('연결', ''), 'IQ', defined)
            if prefix in ('F', 'O'):
                links(row['번호'], row.get('근거', ''), 'E' if prefix == 'F' else 'IF', defined)
            if prefix == 'O' and any(empty(row.get(c)) for c in ('기회', '고려사항', '실행 방안 예시')):
                error(row['번호'], '실행 방안·기회·고려사항 누락')

    for i in range(7):
        for ref in sorted(tokens(chapters[i], 'QIEFO') - defined):
            error('06_report.md', f'{i}장 미등록 참조 {ref}')
    routes = {'시민', '전문가', '기관'}
    planned, done, reported, ids = set(), set(), set(), set()
    for row in records('07_plan.md', '경로', '대상과 선정 기준', '질문 번호', '방식·일정·담당',
                       '동의·접근성·이해충돌 대책', '상태', '결과 또는 제약·후속 조치'):
        route = row['경로']
        if (route not in routes or route in planned or row['상태'] not in ('완료', '미실시')
                or any(empty(v) for v in row.values())):
            error('07_plan.md', '경로 중복·미등록, 계획 중이거나 기록 미완료')
        planned.add(route)
        links('07_plan.md', row['질문 번호'], 'Q', defined)
        if row['상태'] == '완료':
            done.add(route)
    if planned != routes:
        error('07_plan.md', '시민·전문가·기관별 실시 여부를 기록하세요')
    for i, row in enumerate(records('07_review.md', '번호', '경로', '일자', '집단', '원자료', '위치',
                                    '이용 범위', '이해관계', '의견', '연결', '처리', '사유·변경 내용'), 1):
        where = f'07_review.md 행 {i}'
        register(row, 'R', ids)
        if any(empty(v) for v in row.values()):
            error(where, '의견 처리 필수 항목 누락')
        if row['처리'] not in ('반영', '일부반영', '미반영') or row['이용 범위'] not in ('내부', '요약', '인용'):
            error(where, '처리 보류 또는 이용 범위 미확인')
        try:
            date.fromisoformat(row['일자'])
        except ValueError:
            error(where, '일자 형식 오류')
        source = row['원자료']
        if re.search(r'모의|페르소나|07_panel_|simulation|synthetic', source + row['경로'] + row['집단'], re.I):
            error(where, '모의 자료는 실제 의견으로 등록할 수 없음')
        try:
            path = (root / source).resolve()
            if re.search(r'모의|페르소나|07_panel_|simulation|synthetic', path.name, re.I):
                raise ValueError()
            path.relative_to(root.resolve() / 'sources')
            if not source.startswith('sources/') or not path.is_file() or not path.stat().st_size:
                raise ValueError()
        except (OSError, RuntimeError, ValueError):
            error(where, 'sources/ 내부의 비어 있지 않은 원자료 파일 필요')
        links(where, row['연결'], 'IFO', defined)
        reported.add(row['경로'])
    if not done or reported != done:
        error('07_review.md', '완료한 참여 경로와 실제 의견이 불일치하거나 검토 실적 없음')
    if not ids or ids != tokens(actual.group(1) if actual else '', 'R'):
        error('06_report.md', '7.1 실제 검토와 의견대장 R번호 불일치')
