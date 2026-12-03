"""Sweep Video Downloader privacy policy (privacy/video-downloader.md).

Run: python _tests/test_policy_video_downloader.py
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
PATH = os.path.join(REPO, "privacy", "video-downloader.md")

FIELDS = ("pageUrl", "mediaUrl", "kind", "stage", "httpStatus", "errorCode",
          "appVersion", "os", "engine")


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


class VideoDownloaderPolicy(unittest.TestCase):

    def test_front_matter(self):
        front, _ = split_front(read())
        for line in ("layout: policy-bilingual",
                     "permalink: /privacy/video-downloader/",
                     "date: 2026-12-03",
                     "lang: ko"):
            self.assertIn(line, front)
        self.assertTrue(any(l.startswith("title_ko:") and "몽땅 동영상 다운로더" in l for l in front))
        self.assertTrue(any(l.startswith("title_en:") and "Video Downloader" in l for l in front))

    def test_sections(self):
        text = read()
        for lang in ("ko", "en"):
            block = lang_block(text, lang)
            for n in range(1, 9):
                with self.subTest(lang=lang, section=n):
                    self.assertRegex(block, rf"(?m)^### {n}\. ")

    def test_ko_contents(self):
        block = lang_block(read(), "ko")
        for word in FIELDS + ("`app`", "미리보기", "동의", "쿠키", "토큰", "기기 식별자",
                              "이메일", "Firestore", "Claude", "매일", "30일", "Movies/몽땅",
                              "AdMob", "UMP", "구독", "Google Play", "만 13세",
                              "moonkimvision@gmail.com", "Firebase Analytics", "AD_ID",
                              "video_downloader_premium", "전면 광고", "광고 개인정보 설정",
                              "광고 ID를 재설정", "결제 및 정기 결제", "제목", "제3자 제공",
                              ):
            with self.subTest(word=word):
                self.assertIn(word, block)

    def test_en_contents(self):
        block = lang_block(read(), "en")
        for word in FIELDS + ("`app`", "preview", "agree", "cookies", "tokens",
                              "device identifier", "Firestore", "Claude", "every day",
                              "30 days", "Movies/몽땅", "AdMob", "UMP", "subscription",
                              "Google Play", "under 13", "moonkimvision@gmail.com",
                              "Firebase Analytics", "AD_ID", "video_downloader_premium",
                              "interstitial", "Ad privacy settings", "reset your advertising ID",
                              "Payments & subscriptions", "titles"):
            with self.subTest(word=word):
                self.assertIn(word, block)

    def test_no_other_app_leftovers(self):
        text = read()
        for word in ("티어리스트", "Tier List", "tierlist_remove_ads", "Riot", "관세",
                     "의견 보내기", "lumi_remove_ads"):
            with self.subTest(word=word):
                self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main(verbosity=1)
