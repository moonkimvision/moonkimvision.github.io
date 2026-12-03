---
layout: policy-bilingual
title_ko: "QR 스캐너 개인정보처리방침"
title_en: "QR Scanner Privacy Policy"
title: "QR Scanner Privacy Policy"
permalink: /privacy/qr-scanner/
date: 2026-11-07
lang: ko
---

<div class="lang-ko" markdown="1">

moonkimvision("회사", "저희")은 QR 스캐너 앱(이하 "서비스")을 무료로 제공합니다.

본 페이지는 서비스 이용 시 개인정보의 수집·이용·공개에 관한 정책을 안내합니다.  
서비스를 이용함으로써 본 정책에 동의하는 것으로 간주됩니다.

---

### 1. 수집하는 정보

**저희는 의견 보내기에 직접 적은 이메일 주소를 빼면 이름·이메일·전화번호 같은 개인정보를 받지 않습니다.** 서비스에는 회원가입·로그인이 없습니다. 광고는 하단 배너, 가끔 나오는 전면 광고, 직접 눌러야 나오는 선택형 보상 광고가 있습니다(4번).

**기기 안에만 저장되는 정보**  
스캔·생성한 코드 기록, 즐겨찾기, 선물함(코드펫·장비·도감)은 **기기 내부 저장소에만 저장**되며 서버로 보내지 않습니다. 앱을 삭제하면 함께 삭제됩니다.

**카메라 (CAMERA)**  
QR 코드와 바코드를 실시간으로 인식하는 데에만 사용합니다. 카메라 영상은 기기 안에서 처리되며 저장하거나 전송하지 않습니다.

**사진 선택**  
"이미지에서 스캔"을 쓰면 사용자가 고른 사진 한 장만 시스템 사진 선택기로 읽어 코드를 찾습니다. 사진첩 전체 접근 권한은 사용하지 않습니다.

**사진 저장**  
만든 QR 코드를 저장하면 사진첩의 `Pictures/QRScanner` 폴더에 이미지가 저장됩니다.

연락처 추가·캘린더 일정 추가·Wi-Fi 연결은 각 시스템 앱으로 내용을 넘겨 사용자가 직접 저장하는 방식이며, 서비스가 연락처·캘린더·위치를 읽지 않습니다.

**의견 보내기**  
앱 안에서 의견을 보내면 쓴 내용, 선택해서 적은 이메일 주소, 앱 버전, 기기 모델, OS 버전, 언어 설정이 Google Firebase(Firestore) 서버로 전송되어 문의 확인과 답변, 앱 개선에만 쓰입니다. 기기나 사람을 알아볼 수 있는 식별자는 보내지 않습니다. 앱 개선 일감으로 삼을지 검토할 때는 쓴 내용이 AI 도구(Anthropic Claude)로 전달될 수 있습니다. 이때 이메일 주소와 전화번호는 가리고 보냅니다. 처리한 뒤 1년 안에 지웁니다.

---

### 2. 상품 정보 조회 (인터넷)

상품 바코드를 스캔하거나 입력하면, 상품 정보를 찾기 위해 **바코드 번호만** 아래 공개 데이터베이스로 보냅니다.

- Open Food Facts — world.openfoodfacts.org
- Open Beauty Facts — world.openbeautyfacts.org
- Open Products Facts — world.openproductsfacts.org
- Open Library (도서 ISBN) — openlibrary.org, covers.openlibrary.org

이 요청에는 개인정보가 포함되지 않습니다. 다만 일반적인 인터넷 통신처럼, 해당 서버가 요청 시 IP 주소 등 기술 정보를 받을 수 있으며 이는 각 서버 운영자의 정책을 따릅니다.

QR 코드 안의 링크는 사용자가 "열기"를 누를 때만 브라우저로 엽니다. 링크 안전 검사는 기기 안에서만 이루어지며, 검사하려고 주소를 외부로 보내지 않습니다.

"웹 검색"을 누르면 스캔한 내용이 검색어로 담긴 Google 검색 페이지가 브라우저에서 열립니다. 이 검색은 사용자가 누를 때만 이루어지며 Google의 정책을 따릅니다.

---

### 3. 코드 인식 (Google ML Kit)

코드 인식에는 Google Play 서비스의 ML Kit 바코드 스캔을 사용합니다. 이미지는 기기 안에서 처리되며 Google로 보내지 않습니다. 다만 Google은 기능 개선과 문제 해결을 위해 ML Kit 사용 통계(사용 횟수, 오류, 기기·앱 정보 등)를 수집할 수 있습니다. 자세한 내용은 [ML Kit 데이터 공개](https://developers.google.com/ml-kit/android-data-disclosure)와 [Google 개인정보처리방침](https://policies.google.com/privacy)을 참고하십시오.

---

### 4. 광고와 이용 통계 (Google AdMob · Firebase Analytics)

Google AdMob 광고를 다음과 같이 보여 줍니다.

- **배너 광고:** 스캔·만들기·기록·선물함 화면 하단에 하나씩 있습니다.
- **전면 광고:** 포획 결과 시트나 합성 결과 창을 닫을 때 가끔 나옵니다. 두 번째 실행부터 나오고, 처음 몇 번의 결과에는 나오지 않으며, 최소 3분 간격을 둡니다.
- **보상형 광고:** 오늘의 선물에서 "2배 받기"를 직접 눌렀을 때만 나오는 선택 광고입니다(하루 한 번). 보지 않아도 기본 선물은 받습니다.

결과 창이 열려 있는 동안과 선물 열기 화면에는 광고가 없습니다. Google은 광고 게재·성과 측정·부정 행위 방지를 위해 다음 정보를 수집·처리할 수 있습니다.

- 광고 ID 등 기기 식별자
- IP 주소와 이를 통한 대략적인 위치
- 기기·앱 정보, 광고 노출·클릭 기록, 비정상 종료 등 진단 정보

**스캔한 코드의 내용, 기록, 선물함은 광고 요청에 쓰지 않으며 Google에 보내지 않습니다.**

유럽경제지역(EEA)·영국·스위스 사용자에게는 처음 실행할 때 광고 개인정보 동의 화면이 표시되며, 기록 화면 상단의 "광고 개인정보 옵션"(방패 아이콘)에서 언제든지 선택을 바꿀 수 있습니다. 기기 설정에서 광고 ID를 재설정하거나 맞춤 광고를 끌 수도 있습니다.

Google의 데이터 처리 방식은 [Google 파트너 사이트·앱 데이터 사용 방식](https://policies.google.com/technologies/partner-sites)과 [AdMob 데이터 공개](https://developers.google.com/admob/android/privacy/play-data-disclosure)를 참고하십시오.

**이용 통계 (Google Firebase Analytics)**  
앱이 어떻게 쓰이는지 파악하고 개선하기 위해 Google Firebase Analytics를 사용합니다. 다음 정보가 Google로 전송됩니다.

- 앱 인스턴스 ID, 광고 ID 등 기기 식별자
- 앱 실행, 화면 이동, 사용 시간 같은 앱 사용 기록과 주요 기능을 사용했다는 사실(예: 코드 스캔, 코드펫 획득). 기능 이름만 보내고 내용은 보내지 않습니다.
- 기기 모델, 운영체제 버전, 언어, 앱 버전, IP 주소로 추정한 국가·지역

**스캔한 코드의 내용, 기록, 선물함은 이용 통계에 들어가지 않으며 Google에 전달되지 않습니다.** 수집한 통계는 서비스 개선에만 쓰며 개인을 식별하는 데 쓰지 않습니다. Google의 처리 방식은 [Firebase 개인정보 보호 안내](https://firebase.google.com/support/privacy)를 참고하십시오. 기기 설정에서 광고 ID를 재설정하거나 삭제할 수 있습니다.

**광고와 이용 통계 외의 분석·추적 도구는 사용하지 않으며, 개인정보를 판매하거나 광고·이용 통계 외의 목적으로 제3자에게 제공하지 않습니다.** 다만 의견 보내기로 보낸 내용은 1항에서 설명한 대로 Google Firebase에 저장되고 AI 도구(Anthropic Claude)로 전달될 수 있습니다.

---

### 5. 백업

**Android 자동 백업**  
기기에서 Google 백업이 켜져 있으면 Android 운영체제가 앱 데이터(스캔·생성 기록, 즐겨찾기, 선물함)를 사용자의 Google 계정에 백업합니다. 이 백업은 Google이 관리하며 저희는 접근할 수 없습니다. 기기 설정에서 백업을 끌 수 있습니다.

---

### 6. 이용자의 권리 (GDPR · CCPA)

- 기기에 저장된 데이터는 앱 안에서 기록을 지우거나, 앱 데이터를 지우거나, 앱을 삭제하면 언제든지 삭제됩니다.
- 의견 보내기로 보낸 내용을 빼면 저희는 사용자 데이터를 서버에 보관하지 않습니다. 보낸 의견의 열람·삭제는 아래 이메일로 요청할 수 있습니다.
- Google 계정에 저장된 백업은 Google 계정 설정에서 삭제할 수 있습니다.

**저희는 개인정보를 판매하지 않습니다.**

---

### 7. 아동 개인정보 보호

본 서비스는 만 13세 미만 아동을 대상으로 하지 않습니다. 궁금한 점이 있는 보호자는 아래 이메일로 연락해 주십시오.

---

### 8. 개인정보처리방침 변경

본 방침은 수시로 업데이트될 수 있습니다. 변경 사항은 이 페이지에 게시합니다.

---

### 9. 문의

개인정보처리방침에 관한 문의 사항은 아래로 연락해 주십시오.

**moonkimvision@gmail.com**

</div>

<div class="lang-en" markdown="1">

moonkimvision ("we," "us," or "our") provides the QR Scanner app (the "Service") free of charge.

This page explains our policies on the collection, use, and disclosure of personal information when you use the Service.  
By using the Service, you agree to this policy.

---

### 1. Information Collection and Use

**Apart from an email address you choose to enter when sending feedback, we do not ask for personal information such as your name, email, or phone number.** The Service has no sign-up and no login. Ads consist of a bottom banner, an occasional full-screen (interstitial) ad, and an optional rewarded ad that plays only when you tap for it (section 4).

**Stored only on your device**  
Your scan and creation history, favorites, and gift box (Code Pets, items, collection) are **stored only on your device** and are never sent to our servers. They are deleted when you uninstall the app.

**Camera (CAMERA)**  
Used only to recognize QR codes and barcodes in real time. Camera frames are processed on your device and are never stored or transmitted.

**Photo picker**  
When you use "Scan from image," the app reads only the single photo you choose through the system photo picker. It does not request access to your whole photo library.

**Saving images**  
When you save a QR code you created, the image is saved to the `Pictures/QRScanner` folder in your gallery.

Adding contacts, adding calendar events, and joining Wi-Fi networks hand the information to the respective system apps, where you save it yourself. The Service does not read your contacts, calendar, or location.

**Send Feedback**  
When you send feedback in the app, what you write, the email address you choose to enter, the app version, device model, OS version, and language setting are sent to Google Firebase (Firestore) servers and are used only to review and respond to your inquiry and to improve the app. We do not send any identifier that could recognize your device or you. When we review whether to make your feedback an app improvement task, what you write may be sent to an AI tool (Anthropic Claude). Email addresses and phone numbers are masked before it is sent. We delete this information within one year after handling it.

---

### 2. Product Lookups (Internet)

When you scan or enter a product barcode, the Service sends **only the barcode number** to these public databases to find product information:

- Open Food Facts — world.openfoodfacts.org
- Open Beauty Facts — world.openbeautyfacts.org
- Open Products Facts — world.openproductsfacts.org
- Open Library (book ISBNs) — openlibrary.org, covers.openlibrary.org

These requests contain no personal information. As with any internet request, these servers may receive technical information such as your IP address, which is governed by each operator's own policy.

Links inside QR codes are opened in your browser only when you tap "Open." Link safety checks run entirely on your device; addresses are not sent anywhere to be checked.

When you tap "Web search," a Google search page with the scanned content as the query opens in your browser. This search happens only when you tap it and is governed by Google's policies.

---

### 3. Code Recognition (Google ML Kit)

Code recognition uses ML Kit barcode scanning from Google Play services. Images are processed on your device and are not sent to Google. However, Google may collect ML Kit usage statistics (such as usage counts, errors, and device and app information) to improve the feature and troubleshoot problems. See the [ML Kit data disclosure](https://developers.google.com/ml-kit/android-data-disclosure) and the [Google Privacy Policy](https://policies.google.com/privacy).

---

### 4. Advertising and Analytics (Google AdMob · Firebase Analytics)

We show Google AdMob ads as follows.

- **Banner ads:** The Scan, Create, History, and Gift box screens each show one banner ad at the bottom.
- **Interstitial ads:** A full-screen ad appears occasionally when you close the catch result sheet or the fusion result window. It starts from the second launch, does not appear for your first few results, and is shown at least 3 minutes apart.
- **Rewarded ads:** An optional ad that plays only when you tap "Get 2x" on the daily gift (once a day). You receive the basic gift even if you do not watch it.

There are no ads while a result window is open or on the gift opening screen. Google may collect and process the following to serve and measure ads and to prevent fraud:

- Device identifiers such as the advertising ID
- IP address and approximate location derived from it
- Device and app information, ad impressions and clicks, and diagnostics such as crash logs

**The content of the codes you scan, your history, and your gift box are never used in ad requests and are never sent to Google.**

Users in the European Economic Area, the UK, and Switzerland are shown an ad privacy consent message on first launch and can change their choice at any time with "Ad privacy options" (the shield icon) at the top of the History screen. You can also reset your advertising ID or opt out of personalized ads in your device settings.

For how Google handles this data, see [How Google uses information from sites or apps that use our services](https://policies.google.com/technologies/partner-sites) and the [AdMob data disclosure](https://developers.google.com/admob/android/privacy/play-data-disclosure).

**Usage Statistics (Google Firebase Analytics)**  
We use Google Firebase Analytics to understand how the app is used and to improve it. The following is sent to Google:

- Device identifiers such as the app instance ID and the advertising ID
- App usage such as app opens, screen views, and time spent, and the fact that a main feature was used (for example, scanning a code or catching a Code Pet). Only the feature name is sent, never the content.
- Device model, operating system version, language, app version, and country or region estimated from the IP address

**The content of the codes you scan, your history, and your gift box are never included in usage statistics and are never sent to Google.** We use these statistics only to improve the Service and not to identify you. For how Google handles this data, see [Privacy and Security in Firebase](https://firebase.google.com/support/privacy). You can reset or delete your advertising ID in your device settings.

**Apart from advertising and usage statistics, we do not use analytics or tracking tools, and we do not sell personal information or provide it to third parties for any purpose other than advertising and usage statistics.** However, feedback you send is stored on Google Firebase and may be passed to an AI tool (Anthropic Claude), as described in Section 1.

---

### 5. Backups

**Android Auto Backup**  
If Google backup is enabled on your device, Android backs up the app's data (scan and creation history, favorites, gift box) to your Google account. Google manages this backup and we cannot access it. You can turn backup off in your device settings.

---

### 6. Your Rights (GDPR · CCPA)

- Data stored on your device can be deleted at any time by clearing history in the app, clearing the app's data, or uninstalling the app.
- Apart from feedback you send, we do not keep user data on any server. To access or delete your feedback, contact us at the email below.
- Backups stored in your Google account can be deleted in your Google account settings.

**We do not sell personal information.**

---

### 7. Children's Privacy

The Service is not directed at children under 13. Parents or guardians with questions may contact us at the email below.

---

### 8. Changes to This Privacy Policy

We may update this policy from time to time. Any changes will be posted on this page.

---

### 9. Contact Us

If you have any questions about this Privacy Policy, please contact us at:

**moonkimvision@gmail.com**

</div>
