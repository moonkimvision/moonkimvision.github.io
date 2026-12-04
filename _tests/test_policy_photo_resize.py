"""Photo Resizer privacy policy (privacy/photo-resize.md, store.toml privacy_slug).

Run: python _tests/test_policy_photo_resize.py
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
PATH = os.path.join(REPO, "privacy", "photo-resize.md")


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


class PhotoResizePolicy(unittest.TestCase):

    def test_front_matter(self):
        front, _ = split_front(read())
        for line in ("layout: policy-bilingual",
                     "permalink: /privacy/photo-resize/",
                     "date: 2026-12-05",
                     "lang: ko"):
            self.assertIn(line, front)
        self.assertTrue(any(l.startswith("title_ko:") and "사진 용량 줄이기" in l for l in front))
        self.assertTrue(any(l.startswith("title_en:") and "Photo Resizer" in l for l in front))

    def test_sections(self):
        text = read()
        for lang in ("ko", "en"):
            block = lang_block(text, lang)
            for n in range(1, 8):
                with self.subTest(lang=lang, section=n):
                    self.assertRegex(block, rf"(?m)^### {n}\. ")

    def test_ko_contents(self):
        block = lang_block(read(), "ko")
        for word in ("AdMob", "배너", "전면 광고", "UMP", "광고 개인정보 설정", "Firebase Analytics",
                     "앱 인스턴스 ID", "대략적인 위치", "photo_resize_remove_ads", "구독",
                     "결제 및 정기 결제", "사진 선택기", "사진 권한", "기기 안", "위치 정보", "EXIF",
                     "Pictures", "로그인이 없", "데이터 지우기", "의견 보내기", "Firestore",
                     "만 13세", "moonkimvision@gmail.com"):
            with self.subTest(word=word):
                self.assertIn(word, block)

    def test_en_contents(self):
        block = lang_block(read(), "en")
        for word in ("AdMob", "banner", "interstitial", "UMP", "Ad privacy settings",
                     "Firebase Analytics", "app instance ID", "approximate location",
                     "photo_resize_remove_ads", "subscription", "Payments & subscriptions",
                     "photo picker", "on your device", "location", "EXIF", "no sign-up or login",
                     "Clear data", "Send feedback", "Firestore", "under 13",
                     "moonkimvision@gmail.com"):
            with self.subTest(word=word):
                self.assertIn(word, block)

    def test_no_other_app_leftovers(self):
        text = read()
        for word in ("끝말잇기", "Word Chain", "word_chain", "우리말샘", "오목", "Omok",
                     "video_downloader", "티어리스트", "보상형", "rewarded"):
            with self.subTest(word=word):
                self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main(verbosity=1)
