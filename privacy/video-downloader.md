---
layout: policy-bilingual
title_ko: "몽땅 동영상 다운로더 개인정보처리방침"
title_en: "Sweep Video Downloader Privacy Policy"
title: "Sweep Video Downloader Privacy Policy"
permalink: /privacy/video-downloader/
date: 2026-12-03
lang: ko
---

<div class="lang-ko" markdown="1">

moonkimvision("회사", "저희")은 몽땅 동영상 다운로더 앱(이하 "서비스")을 무료로 제공합니다.

본 페이지는 서비스 이용 시 개인정보의 수집·이용·공개에 관한 정책을 안내합니다.  
서비스를 이용함으로써 본 정책에 동의하는 것으로 간주됩니다.

---

### 1. 수집하는 정보

**저희는 개인정보를 직접 수집하지 않습니다.** 서비스에는 회원가입·로그인이 없고, 사용자가 동의하고 보내는 다운로드 실패 제보(2항) 외에는 회사 서버로 데이터를 보내지 않습니다. 다만 무료 서비스 운영을 위해 광고를 게재하고 앱 개선을 위해 이용 통계를 쓰며, 광고 제공업체(Google AdMob)와 이용 통계 도구(Google Firebase Analytics)가 아래 3항의 정보를 수집할 수 있습니다.

**받은 영상**  
받은 영상은 **기기의 `Movies/몽땅` 폴더에만 저장**되며, 회사 서버나 다른 곳으로 업로드·전송하지 않습니다. 받은 영상은 사용자가 직접 지우기 전까지 그 폴더에 남습니다.

**웹페이지와 쿠키**  
서비스 안의 브라우저로 연 웹사이트의 쿠키는 그 사이트에서 사용자가 고른 영상을 받는 다운로드 요청에만 씁니다. 쿠키는 회사 서버로 보내지 않고, 실패 제보에도 넣지 않습니다.

**알림 (POST_NOTIFICATIONS) · 백그라운드 다운로드 (FOREGROUND_SERVICE)**  
앱을 닫아도 다운로드가 이어지도록 하고, 진행 상황과 완료를 알림으로 보여 주는 데만 씁니다.

**인터넷 (INTERNET) · 광고 ID (AD_ID)**  
영상을 받고, 광고를 불러오고, 이용 통계를 보내는 데(3항)만 씁니다.

**공유로 받은 링크**  
다른 앱에서 "공유"로 보낸 링크는 영상을 찾는 데만 쓰며 회사로 보내지 않습니다.

**앱 설정과 다운로드 목록**  
설정과 다운로드 기록은 기기 안에만 저장되며, 앱을 삭제하면 함께 삭제됩니다.

**구독 (선택, Google Play 결제)**  
서비스는 광고 제거 월 구독(상품 ID `video_downloader_premium`, 월 자동 갱신)을 판매합니다. 구독은 원하는 사용자만 하는 선택 사항입니다. 구독 결제는 Google Play 결제 시스템이 처리하며, 카드 번호 등 결제 정보는 Google이 처리하고 저희는 받지 않습니다. 앱은 Google Play 결제 라이브러리로 구독이 활성 상태인지(구매 내역)만 확인해 광고를 끄는 데 씁니다. 확인 결과는 기기 안에만 저장하며, 회사 서버로 보내지 않습니다. 구매가 이루어지면 Firebase Analytics가 구매 이벤트(상품, 가격, 통화)를 자동으로 수집할 수 있습니다(3항). 구독 해지는 Google Play 스토어 > 결제 및 정기 결제 > 정기 결제에서 할 수 있습니다.

---

### 2. 다운로드 실패 제보

영상을 받지 못했을 때 앱이 실패 제보를 보내자고 물을 수 있습니다. **제보는 사용자가 보낼 내용을 미리보기로 확인하고 동의했을 때만 보냅니다.** 동의하지 않으면 아무것도 보내지 않습니다.

보내는 항목은 다음뿐입니다.

- `app` — 앱 이름
- `pageUrl`, `mediaUrl` — 영상이 있던 페이지와 영상의 주소. 주소 안의 사용자 정보(아이디·비밀번호), 쿼리(`?` 뒤), `#` 뒤 부분은 빼고, 이메일 모양 글자는 가려서 보냅니다.
- `kind`, `stage` — 영상 종류와 실패한 단계
- `httpStatus`, `errorCode` — 서버 응답 코드와 오류 코드
- `appVersion`, `os`, `engine` — 앱 버전, 운영체제 버전, 다운로드 방식

**이메일 주소, 쿠키, 로그인 토큰, 광고 ID 등 기기 식별자는 보내지 않습니다.**

제보는 Google Firebase(Firestore) 서버에 저장되고, 저희가 매일 옮겨 간 뒤 서버에서 지웁니다. 모은 제보는 AI 도구(Anthropic Claude)로 분석해 다운로드 오류를 고치는 데만 쓰며, **30일 뒤 삭제합니다.**

---

### 3. 광고와 이용 통계 (Google AdMob · Firebase Analytics)

**광고 (Google AdMob)**  
서비스는 전면 광고와 보상형 광고를 보여 주기 위해 Google AdMob을 사용합니다. 보상형 광고는 사용자가 직접 골랐을 때만 나옵니다. 광고 제거 구독 중에는 광고가 나오지 않습니다. Google은 광고 게재·성과 측정·부정 행위 방지를 위해 다음 정보를 수집·처리할 수 있습니다.

- 광고 ID 등 기기 식별자
- IP 주소와 이를 통한 대략적인 위치
- 기기·앱 정보, 광고 노출·클릭 기록, 비정상 종료 등 진단 정보

Google의 데이터 처리 방식은 [Google 개인정보처리방침](https://policies.google.com/privacy)과 [Google 파트너 사이트·앱 데이터 사용 방식](https://policies.google.com/technologies/partner-sites)을 참고하십시오.

**이용 통계 (Google Firebase Analytics)**  
앱이 어떻게 쓰이는지 파악하고 개선하기 위해 Google Firebase Analytics를 사용합니다. 다음 정보가 Google로 전송됩니다.

- 앱 인스턴스 ID, 광고 ID 등 기기 식별자
- 화면의 버튼 누름(화면 탭), 기능 사용, 영상 저장 횟수 같은 앱 사용 이벤트. 화면과 기능의 이름만 보냅니다.
- 앱 안 다른 앱 홍보 카드의 노출·누름
- 광고 제거 구독을 구매한 경우 구매 이벤트(상품, 가격, 통화)
- 기기 모델, 운영체제 버전, 언어, 앱 버전, IP 주소로 추정한 국가·지역

**영상이나 페이지의 주소, 영상 제목, 쿠키는 이용 통계에 넣지 않으며 Google에 보내지 않습니다.** 수집한 통계는 서비스 개선에만 쓰며 개인을 식별하는 데 쓰지 않습니다. Google의 처리 방식은 [Firebase 개인정보 보호 안내](https://firebase.google.com/support/privacy)를 참고하십시오.

**맞춤 광고 거부 방법**  

- 유럽경제지역(EEA)·영국·스위스 사용자에게는 처음 실행할 때 Google의 동의 도구(UMP)로 광고 개인정보 동의 양식이 표시됩니다. 앱의 설정 > "광고 개인정보 설정"에서 언제든지 선택을 바꿀 수 있습니다.
- 모든 사용자는 기기 설정(설정 > Google > 광고 등)에서 광고 ID를 재설정하거나 삭제해 맞춤 광고를 끌 수 있습니다. 이 설정은 이용 통계에도 적용됩니다.

---

### 4. 제3자 제공 및 이용 서비스

서비스는 아래 목적으로만 다음 제3자 서비스에 정보를 보냅니다. 법령에 따른 요청이 있는 경우를 빼면 이 밖의 제3자에게 정보를 제공하지 않습니다.

- Google AdMob — 광고 (3항)
- Google Firebase Analytics — 이용 통계 (3항)
- Google Play 결제 — 구독 결제 (1항)
- Google Firebase(Firestore) — 실패 제보 임시 저장 (2항)
- Anthropic Claude — 실패 제보 분석 (2항)

영상을 받을 때 서비스는 사용자가 연 웹사이트의 서버와 직접 통신합니다. 일반적인 인터넷 통신처럼 그 서버가 IP 주소 등 기술 정보를 받을 수 있으며, 이는 각 사이트 운영자의 정책을 따릅니다. 영상을 받을 때는 각 사이트의 이용약관과 저작권을 지켜 주십시오.

---

### 5. 이용자의 권리 (GDPR · CCPA)

실패 제보에는 사용자를 알아볼 수 있는 정보가 들어가지 않아 개별 제보를 찾아 드리기 어려울 수 있으며, 모든 제보는 30일 뒤 자동으로 삭제됩니다. 궁금한 점은 아래 이메일로 문의해 주십시오. 광고와 이용 통계에 관련된 데이터는 3항의 방법으로 동의를 바꾸거나 광고 ID를 재설정해 관리할 수 있습니다. 기기에 저장된 설정과 기록은 앱 데이터를 지우거나 앱을 삭제하면 삭제되며, `Movies/몽땅` 의 영상은 사용자가 직접 지울 수 있습니다. 구독의 해지와 환불은 Google Play 스토어 > 결제 및 정기 결제 > 정기 결제에서 할 수 있습니다.

**저희는 개인정보를 판매하지 않습니다.**

---

### 6. 아동 개인정보 보호

본 서비스는 만 13세 미만 아동을 대상으로 하지 않으며, 저희는 누구의 개인정보도 직접 수집하지 않습니다. 궁금한 점이 있는 보호자는 아래 이메일로 연락해 주십시오.

---

### 7. 개인정보처리방침 변경

본 방침은 수시로 업데이트될 수 있습니다. 변경 사항은 이 페이지에 게시합니다.

---

### 8. 문의

개인정보처리방침에 관한 문의 사항은 아래로 연락해 주십시오.

**moonkimvision@gmail.com**

</div>

<div class="lang-en" markdown="1">

moonkimvision ("we," "us," or "our") provides the Sweep Video Downloader app (몽땅 동영상 다운로더, the "Service") free of charge.

This page explains our policies on the collection, use, and disclosure of personal information when you use the Service.  
By using the Service, you agree to this policy.

---

### 1. Information Collection and Use

**We do not collect personal information ourselves.** The Service has no sign-up or login, and apart from download failure reports you agree to send (Section 2), it does not send data to our servers. To keep the Service free, it shows ads, and to improve the app it uses usage statistics; our ad provider (Google AdMob) and analytics tool (Google Firebase Analytics) may collect the information described in Section 3.

**Downloaded videos**  
Downloaded videos are **saved only in the `Movies/몽땅` folder on your device** and are never uploaded or sent to our servers or anywhere else. They stay in that folder until you delete them.

**Web pages and cookies**  
Cookies from websites you open in the Service's browser are used only for the download request for the video you chose on that site. Cookies are never sent to our servers and are never included in failure reports.

**Notifications (POST_NOTIFICATIONS) · Background downloads (FOREGROUND_SERVICE)**  
Used only to keep downloads running after you leave the app and to show progress and completion in a notification.

**Internet (INTERNET) · Advertising ID (AD_ID)**  
Used only to download videos, load ads, and send usage statistics (Section 3).

**Links shared to the app**  
Links you send to the app with "Share" are used only to find videos and are never sent to us.

**App settings and download list**  
Settings and download history are stored only on your device and are deleted when you uninstall the app.

**Subscription (optional, Google Play Billing)**  
The Service sells a monthly, auto-renewing Remove Ads subscription (product ID `video_downloader_premium`). The subscription is optional. Payments are processed by Google Play Billing; card numbers and other payment details are handled by Google and are never received by us. The app uses the Google Play Billing Library only to check whether your subscription is active (purchase history) so it can turn off ads. The result is stored only on your device and is never sent to our servers. When a purchase is made, Firebase Analytics may automatically collect the purchase event (product, price, currency) (Section 3). You can cancel the subscription in the Google Play Store under Payments & subscriptions > Subscriptions.

---

### 2. Download Failure Reports

When a video fails to download, the app may ask whether to send a failure report. **A report is sent only after you see exactly what will be sent in a preview and agree.** If you do not agree, nothing is sent.

Only the following fields are sent:

- `app` — the app name
- `pageUrl`, `mediaUrl` — the address of the page and of the video. User info (username and password), the query (after `?`), and anything after `#` are removed, and anything that looks like an email address is masked.
- `kind`, `stage` — the type of video and the step that failed
- `httpStatus`, `errorCode` — the server response code and error code
- `appVersion`, `os`, `engine` — the app version, operating system version, and download method

**Email addresses, cookies, login tokens, and device identifiers such as the advertising ID are never sent.**

Reports are stored on Google Firebase (Firestore) servers; we move them off the server every day and then delete them there. Collected reports are analyzed with an AI tool (Anthropic Claude) only to fix download errors, and are **deleted after 30 days.**

---

### 3. Advertising and Analytics (Google AdMob · Firebase Analytics)

**Advertising (Google AdMob)**  
The Service uses Google AdMob to show interstitial and rewarded ads. Rewarded ads appear only when you choose to watch one. No ads are shown while you have the Remove Ads subscription. Google may collect and process the following to serve and measure ads and to prevent fraud:

- Device identifiers such as the advertising ID
- IP address and approximate location derived from it
- Device and app information, ad impressions and clicks, and diagnostics such as crash logs

For how Google handles this data, see the [Google Privacy Policy](https://policies.google.com/privacy) and [How Google uses information from sites or apps that use our services](https://policies.google.com/technologies/partner-sites).

**Usage Statistics (Google Firebase Analytics)**  
We use Google Firebase Analytics to understand how the app is used and to improve it. The following is sent to Google:

- Device identifiers such as the app instance ID and advertising ID
- App usage events such as button taps on screens, feature use, and the number of videos saved. Only the names of screens and features are sent.
- Impressions and taps on in-app cards promoting our other apps
- If you buy the Remove Ads subscription, the purchase event (product, price, currency)
- Device model, OS version, language, app version, and country/region estimated from your IP address

**Video or page addresses, video titles, and cookies are never included in usage statistics or sent to Google.** Statistics are used only to improve the Service and never to identify individuals. For how Google handles this data, see [Privacy and Security in Firebase](https://firebase.google.com/support/privacy).

**How to opt out of personalized ads**  

- Users in the European Economic Area, the UK, and Switzerland are shown an ad privacy consent form through Google's consent tool (UMP) on first launch, and can change their choice at any time under Settings > "Ad privacy settings" in the app.
- Any user can reset or delete the advertising ID in the device settings (for example, Settings > Google > Ads) to opt out of personalized ads. You can reset your advertising ID at any time; this also applies to usage statistics.

---

### 4. Sharing with Third Parties and Services Used

The Service sends information to the following third-party services only for the purposes listed. Except where required by law, we do not provide information to any other third party.

- Google AdMob — advertising (Section 3)
- Google Firebase Analytics — usage statistics (Section 3)
- Google Play Billing — subscription payments (Section 1)
- Google Firebase (Firestore) — temporary storage of failure reports (Section 2)
- Anthropic Claude — analysis of failure reports (Section 2)

When downloading, the Service communicates directly with the servers of the website you opened. As with any internet request, those servers may receive technical information such as your IP address, which is governed by each site operator's own policy. Please respect each site's terms of use and copyright when downloading videos.

---

### 5. Your Rights (GDPR · CCPA)

Failure reports contain nothing that identifies you, so we may not be able to find an individual report, and all reports are deleted automatically after 30 days. For any questions, contact us at the email below. Advertising and analytics data can be managed by changing your consent or resetting your advertising ID as described in Section 3. Settings and history stored on your device are deleted when you clear the app's data or uninstall the app, and you can delete the videos in `Movies/몽땅` yourself. You can cancel or request a refund for the subscription in the Google Play Store under Payments & subscriptions > Subscriptions.

**We do not sell personal information.**

---

### 6. Children's Privacy

The Service is not directed at children under 13, and we do not ourselves collect personal information from anyone. Parents or guardians with questions may contact us at the email below.

---

### 7. Changes to This Privacy Policy

We may update this policy from time to time. Any changes will be posted on this page.

---

### 8. Contact Us

If you have any questions about this Privacy Policy, please contact us at:

**moonkimvision@gmail.com**

</div>
