"""Synthetic records for the final handoff checks. No real participants."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from test_ta_check import GOOD, SCRIPT, write


class FieldTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / 'ta'
        self.files = dict(GOOD)
        del self.files['07_panel_citizen_261121.md']
        for i in range(1, 7):
            self.files[f'gates/G{i}_261212.md'] = f'# G{i} — 진행\n'
        self.files.update({
            '00_request.md': '시험 의뢰',
            'sources/minutes.md': '테스트용 검토 의견',
            '07_plan.md': """| 경로 | 대상과 선정 기준 | 질문 번호 | 방식·일정·담당 | 동의·접근성·이해충돌 대책 | 상태 | 결과 또는 제약·후속 조치 |
|---|---|---|---|---|---|---|
| 시민 | H1 | Q1 | 서면 검토 | 내부 | 미실시 | 참여자 모집 지연 |
| 전문가 | 연구진 | Q2 | 면담 | 동의 확인 | 완료 | R1 |
| 기관 | 집행 기관 | Q2 | 서면 | 내부 | 미실시 | 회신 대기 |
""",
            '07_review.md': """| 번호 | 경로 | 일자 | 집단 | 원자료 | 위치 | 이용 범위 | 이해관계 | 의견 | 연결 | 처리 | 사유·변경 내용 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 전문가 | 2026-11-12 | 연구진 | sources/minutes.md | 1쪽 | 요약 | 확인 | 비용 확인 | O1 | 반영 | 비용 추가 |
"""})
        self.files['06_report.md'] = GOOD['06_report.md'].replace(
            '## 3.', '## 2. 기술 개요\n대상 기술\n## 3.').replace(
            '## 5.', '## 4. 변화 신호\n신호 검토\n## 5.').replace(
            '### 7.2 모의 검토(AI 페르소나)', 'R1 비용 확인 반영')

    def check(self, expected=1, reason=''):
        write(self.root, self.files)
        run = subprocess.run([sys.executable, str(SCRIPT), str(self.root), '--final', '--json'],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, expected, run.stderr + run.stdout)
        self.assertIn(reason, str(json.loads(run.stdout)))

    def test_full_without_simulation(self):
        self.check(0)

    def test_hold(self):
        self.files['gates/G5_261212.md'] += '# G5 — 보류\n'
        self.check(reason='진행 미확인')

    def test_orphan_report_reference(self):
        self.files['06_report.md'] = self.files['06_report.md'].replace('O0·O1', 'O0·O3')
        self.check(reason='미등록 참조 O3')

    def test_empty(self):
        self.files = {'_log.md': ''}
        self.check(reason='파일 없음')

    def test_missing_source(self):
        del self.files['sources/minutes.md']
        self.check(reason='원자료')

    def test_unresolved(self):
        self.files['07_review.md'] = self.files['07_review.md'].replace('반영', '보류')
        self.check(reason='보류')

    def test_wrong_link(self):
        self.files['04_evidence.md'] = GOOD['04_evidence.md'].replace('| E1 | 부족', '| E9 | 부족')
        self.check(reason='E9')

    def test_report_mismatch(self):
        self.files['06_report.md'] = self.files['06_report.md'].replace('R1', 'R2')
        self.check(reason='R번호')

    def test_simulation(self):
        self.files['07_review.md'] = self.files['07_review.md'].replace('연구진', '모의 패널')
        self.check(reason='모의 자료')

    def test_repeated_id(self):
        self.files['07_review.md'] += self.files['07_review.md'].splitlines()[-1] + '\n'
        self.check(reason='중복')

    def test_unreported_route(self):
        self.files['07_plan.md'] = self.files['07_plan.md'].replace('미실시', '완료')
        self.check(reason='참여 경로')

    def test_external_path(self):
        self.files['07_review.md'] = self.files['07_review.md'].replace('minutes.md', '../00_request.md')
        self.check(reason='원자료')

    def test_no_signal_with_reason(self):
        del self.files['03_signals/S-261107-01.md']
        self.files['03_watch_261107.md'] += '\n- 신호 없음 사유: 조사 기간 내 발표 없음\n'
        self.check(0)

    def test_init_and_repeat(self):
        req = self.root.parent / 'input.md'
        req.write_text('기술영향평가 의뢰', encoding='utf-8')
        cmd = [sys.executable, str(SCRIPT.with_name('ta_init.py')), str(self.root), '--request', str(req)]
        subprocess.run(cmd, check=True, capture_output=True)
        self.assertEqual(req.read_bytes(), (self.root / '00_request.md').read_bytes())
        req.write_text('다른 의뢰', encoding='utf-8')
        self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 2)
        self.assertNotEqual(req.read_bytes(), (self.root / '00_request.md').read_bytes())
