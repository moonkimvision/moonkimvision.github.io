"""Customs Calculator privacy policy (privacy/customs-calc.md, store.toml privacy_slug).

Run: python _tests/test_policy_customs_calc.py
"""
import os
import re
import sys
import unittest

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(REPO, "privacy", "customs-calc.md")


def read():
    with open(PATH, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def split_front(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    assert m, "front matter missing"
    return m.group(1).split("\n"), m.group(2)


def lang_block(text, lang):
    start = text.index(f'<div class="lang-{lang}"')
    end = text.index('<div class="lang-en"') if lang == "ko" else len(text)
    return text[start:end]


class CustomsCalcPolicy(unittest.TestCase):

    def test_front_matter(self):
        front, _ = split_front(read())
        for line in ("layout: policy-bilingual",
                     "permalink: /privacy/customs-calc/",
                     "date: 2026-12-01",
                     "lang: ko"):
            self.assertIn(line, front)
        self.assertTrue(any(l.startswith("title_ko:") and "직구 관세 계산기" in l for l in front))
        self.assertTrue(any(l.startswith("title_en:") and "Customs Calculator" in l for l in front))

    def test_sections(self):
        text = read()
        for lang in ("ko", "en"):
            block = lang_block(text, lang)
            for n in range(1, 8):
                with self.subTest(lang=lang, section=n):
                    self.assertRegex(block, rf"(?m)^### {n}\. ")

    def test_ko_contents(self):
        block = lang_block(read(), "ko")
        for word in ("관세청 앱이 아니에요", "UNI-PASS", "운송장 번호", "개인통관고유부호",
                     "AdMob", "UMP", "광고 개인정보 설정", "Firebase Analytics",
                     "앱 인스턴스 ID", "광고 제거", "구독", "기기", "데이터 지우기",
                     "만 13세", "로그인이 없", "moonkimvision@gmail.com"):
            with self.subTest(word=word):
                self.assertIn(word, block)

    def test_en_contents(self):
        block = lang_block(read(), "en")
        for word in ("not an official", "UNI-PASS", "tracking number",
                     "Personal Customs Clearance Code", "AdMob", "UMP",
                     "Ad privacy settings", "Firebase Analytics", "app instance ID",
                     "Remove Ads", "subscription", "Clear data", "under 13",
                     "no sign-up or login", "moonkimvision@gmail.com"):
            with self.subTest(word=word):
                self.assertIn(word, block)

    def test_no_other_app_leftovers(self):
        text = read()
        for word in ("개똥", "Dog Poo", "트레이너 센터", "Trainer Center", "오목", "Omok",
                     "보상형 광고(", "Firestore", "의견 보내기"):
            with self.subTest(word=word):
                self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main(verbosity=1)
