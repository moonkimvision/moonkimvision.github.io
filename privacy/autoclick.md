---
layout: policy-bilingual
title_ko: "오토터치 개인정보처리방침"
title_en: "AutoTouch Privacy Policy"
title: "AutoTouch Privacy Policy"
permalink: /privacy/autoclick/
date: 2026-12-01
lang: ko
---

<div class="lang-ko" markdown="1">

moonkimvision("회사", "저희")은 자동 클릭 앱 오토터치(이하 "서비스")을 무료로 제공합니다. 광고를 없애는 선택 구독(광고 제거, 앱 안 결제)이 있습니다.

본 페이지는 서비스 이용 시 개인정보의 수집·이용·공개에 관한 정책을 안내합니다.  
서비스를 이용함으로써 본 정책에 동의하는 것으로 간주됩니다.

---

### 1. 수집하는 정보

**저희는 의견 보내기에 직접 적은 이메일 주소를 빼면 이름·이메일·전화번호 같은 개인정보를 받지 않습니다.** 서비스에는 회원가입·로그인이 없습니다. 인터넷 연결은 홈 화면 하단 광고와 앱 이용 통계(4항), 광고 제거 구독 결제(4항), 사용자가 직접 보내는 의견에만 사용합니다.

**기기 안에만 저장되는 정보**  
사용자가 만든 클릭 스크립트(이름, 클릭·스와이프 위치와 시간 간격, 반복 횟수·시간)는 **기기 내부 저장소에만 저장**되며, 자동 클릭을 실행하는 데만 쓰입니다. 스크립트는 저희나 광고 회사에 보내지 않습니다.

**의견 보내기**  
앱 안에서 의견을 보내면 쓴 내용, 선택해서 적은 이메일 주소, 앱 버전, 기기 모델, OS 버전, 언어 설정이 Google Firebase(Firestore) 서버로 전송되어 문의 확인과 답변, 앱 개선에만 쓰입니다. 기기나 사람을 알아볼 수 있는 식별자는 보내지 않습니다. 앱 개선 일감으로 삼을지 검토할 때는 쓴 내용이 AI 도구(Anthropic Claude)로 전달될 수 있습니다. 이때 이메일 주소와 전화번호는 가리고 보냅니다. 처리한 뒤 1년 안에 지웁니다.

---

### 2. 접근성 서비스 (AccessibilityService API)

서비스는 사용자가 지정한 화면 위치에 클릭과 스와이프를 실행하기 위해 Android 접근성 서비스 API를 사용합니다. 접근성 서비스를 켜기 전에 앱 안에서 사용 안내를 보여 주고 동의를 받습니다.

- 접근성 서비스는 **클릭·스와이프 동작을 보내는 데만** 사용합니다.
- **화면 내용, 다른 앱의 정보, 사용자가 입력한 텍스트를 읽지 않습니다.**
- 접근성 서비스를 통해 얻은 정보를 수집·저장·전송하지 않습니다.
- 조작 패널과 위치 표시는 접근성 오버레이로 화면 위에 그립니다.
- 기기 설정 > 접근성에서 언제든지 끌 수 있습니다.

위치·연락처·사진·카메라·마이크·화면 녹화 권한은 사용하지 않습니다.

---

### 3. 백업, 내보내기와 가져오기

**Android 자동 백업**  
기기에서 Google 백업이 켜져 있으면 Android 운영체제가 스크립트를 사용자의 Google 계정에 백업합니다. 이 백업은 Google이 관리하며 저희는 접근할 수 없습니다. 기기 설정에서 백업을 끌 수 있습니다.

**스크립트 내보내기·가져오기**  
사용자가 직접 내보내기를 실행하면 스크립트가 JSON 파일로 사용자가 고른 위치에 저장됩니다. 가져오기도 사용자가 고른 파일만 읽습니다.

---

### 4. 광고, 이용 통계와 결제 (Google AdMob · Firebase Analytics · Google Play 결제)

서비스는 홈 화면 하단 배너 광고를 위해 Google AdMob을 사용합니다. 광고는 앱 화면에만 표시되며, 조작 패널이나 다른 앱 화면 위에는 표시되지 않습니다. Google은 광고 게재·성과 측정·부정 행위 방지를 위해 다음 정보를 수집·처리할 수 있습니다.

- 광고 ID 등 기기 식별자
- IP 주소와 이를 통한 대략적인 위치
- 기기·앱 정보, 광고 노출·클릭 기록, 비정상 종료 등 진단 정보

접근성 서비스로 얻는 정보는 없으며, 화면 내용·입력한 텍스트·클릭 스크립트는 광고에 쓰이지 않습니다.

유럽경제지역(EEA)·영국·스위스 사용자에게는 처음 실행할 때 광고 개인정보 동의 화면이 표시되며, 홈 화면 위쪽의 "광고 개인정보 설정"에서 언제든지 선택을 바꿀 수 있습니다. 기기 설정에서 광고 ID를 재설정하거나 맞춤 광고를 끌 수도 있습니다.

Google의 데이터 처리 방식은 [Google 개인정보처리방침](https://policies.google.com/privacy)과 [Google 파트너 사이트·앱 데이터 사용 방식](https://policies.google.com/technologies/partner-sites)을 참고하십시오.

**이용 통계 (Google Firebase Analytics)**  
앱이 어떻게 쓰이는지 파악하고 개선하기 위해 Google Firebase Analytics를 사용합니다. 다음 정보가 Google로 전송됩니다.

- 앱 인스턴스 ID, 광고 ID 등 기기 식별자
- 앱 실행, 화면 이동, 사용 시간 같은 앱 사용 기록과 주요 기능을 사용했다는 사실(예: 스크립트 실행). 기능 이름만 보내고 내용은 보내지 않습니다.
- 기기 모델, 운영체제 버전, 언어, 앱 버전, IP 주소로 추정한 국가·지역

**화면 내용, 입력한 텍스트, 클릭 스크립트는 이용 통계에 들어가지 않으며 Google에 전달되지 않습니다.** 수집한 통계는 서비스 개선에만 쓰며 개인을 식별하는 데 쓰지 않습니다. Google의 처리 방식은 [Firebase 개인정보 보호 안내](https://firebase.google.com/support/privacy)를 참고하십시오. 기기 설정에서 광고 ID를 재설정하거나 삭제할 수 있습니다.

**광고 제거 구독 결제 (Google Play)**  
광고 제거 구독(월 자동 갱신)은 Google Play 결제로 처리됩니다. 결제 수단·이름·청구지 같은 결제 정보는 Google이 처리하며 저희는 받지 않습니다. 앱은 구독 중인지 확인하려고 Google Play에서 구매 상태(상품, 구매 토큰)를 받아 기기 안에만 기억합니다.

- 구독하면 Firebase Analytics가 구매 사실(상품, 금액, 통화)을 이용 통계로 Google에 전송합니다.
- 구독 해지와 환불은 Google Play 스토어 > 결제 및 정기 결제에서 할 수 있습니다.
- Google Play의 처리 방식은 [Google 개인정보처리방침](https://policies.google.com/privacy)을 참고하십시오.

---

### 5. 이용자의 권리와 삭제 (GDPR · CCPA)

- 스크립트는 앱 안에서 언제든지 고치거나 삭제할 수 있으며, 앱을 삭제하면 기기에 저장된 데이터도 함께 삭제됩니다.
- Google 계정에 저장된 백업은 Google 계정 설정에서 삭제할 수 있습니다.
- 광고 관련 데이터는 위 4항의 방법으로 동의를 바꾸거나 광고 ID를 재설정해 관리할 수 있습니다.
- 의견 보내기로 보낸 내용과 이메일 주소는 8항의 이메일로 삭제를 요청할 수 있으며, 요청이 없어도 처리한 뒤 1년 안에 지웁니다.
- 구독·구매 내역은 Google Play가 관리하며, Google Play 스토어 > 결제 및 정기 결제에서 확인하고 해지할 수 있습니다.

**저희는 개인정보를 판매하지 않습니다.**

---

### 6. 아동 개인정보 보호

본 서비스는 만 13세 미만 아동을 대상으로 하지 않습니다. 궁금한 점이 있는 보호자는 아래 이메일로 연락해 주십시오.

---

### 7. 개인정보처리방침 변경

본 방침은 수시로 업데이트될 수 있습니다. 변경 사항은 이 페이지에 게시합니다.

---

### 8. 문의

개인정보처리방침에 관한 문의 사항은 아래로 연락해 주십시오.

**moonkimvision@gmail.com**

</div>

<div class="lang-en" markdown="1">

moonkimvision ("we," "us," or "our") provides AutoTouch (오토터치), an automatic tapping app (the "Service"), free of charge. An optional ad-removal subscription (in-app purchase) is available.

This page explains our policies on the collection, use, and disclosure of personal information when you use the Service.  
By using the Service, you agree to this policy.

---

### 1. Information Collection and Use

**Apart from an email address you choose to enter when sending feedback, we do not ask for personal information such as your name, email, or phone number.** The Service has no sign-up or login. It uses the internet only for the banner ad on the home screen, usage statistics (Section 4), the ad-removal subscription purchase (Section 4), and feedback you choose to send.

**Stored only on your device**  
The click scripts you create (name, tap and swipe positions and delays, repeat count or duration) are **stored only on your device** and are used only to run your automation. Scripts are never sent to us or to ad providers.

**Send Feedback**  
When you send feedback in the app, what you write, the email address you choose to enter, the app version, device model, OS version, and language setting are sent to Google Firebase (Firestore) servers and are used only to review and respond to your inquiry and to improve the app. We do not send any identifier that could recognize your device or you. When we review whether to make your feedback an app improvement task, what you write may be sent to an AI tool (Anthropic Claude). Email addresses and phone numbers are masked before it is sent. We delete this information within one year after handling it.

---

### 2. Accessibility Service (AccessibilityService API)

The Service uses the Android Accessibility Service API to perform taps and swipes at the screen positions you choose. Before you turn on the accessibility service, the app shows a disclosure and asks for your consent.

- The accessibility service is used **only to send tap and swipe gestures**.
- **It does not read screen content, information from other apps, or text you type.**
- We do not collect, store, or transmit any information through the accessibility service.
- The control panel and position markers are drawn on screen as accessibility overlays.
- You can turn it off at any time in your device's Settings > Accessibility.

The Service does not use location, contacts, photos, camera, microphone, or screen recording permissions.

---

### 3. Backup, Export, and Import

**Android Auto Backup**  
If Google backup is enabled on your device, Android backs up your scripts to your Google account. Google manages this backup and we cannot access it. You can turn backup off in your device settings.

**Exporting and importing scripts**  
When you choose to export, a script is saved as a JSON file to a location you pick. Import only reads the file you select.

---

### 4. Advertising, Analytics, and Payments (Google AdMob · Firebase Analytics · Google Play Billing)

The Service uses Google AdMob to show a banner at the bottom of the home screen. Ads appear only on the app's own screens, never on the control panel or over other apps. Google may collect and process the following to serve and measure ads and to prevent fraud:

- Device identifiers such as the advertising ID
- IP address and approximate location derived from it
- Device and app information, ad impressions and clicks, and diagnostics such as crash logs

Nothing is obtained through the accessibility service, and screen content, typed text, and your click scripts are never used for ads.

Users in the European Economic Area, the UK, and Switzerland are shown an ad privacy consent message on first launch and can change their choice at any time with "Ad privacy settings" at the top of the home screen. You can also reset your advertising ID or opt out of personalized ads in your device settings.

For how Google handles this data, see the [Google Privacy Policy](https://policies.google.com/privacy) and [How Google uses information from sites or apps that use our services](https://policies.google.com/technologies/partner-sites).

**Usage Statistics (Google Firebase Analytics)**  
We use Google Firebase Analytics to understand how the app is used and to improve it. The following is sent to Google:

- Device identifiers such as the app instance ID and the advertising ID
- App usage such as app opens, screen views, and time spent, and the fact that a main feature was used (for example, running a script). Only the feature name is sent, never the content.
- Device model, operating system version, language, app version, and country or region estimated from the IP address

**Screen content, text you type, and your click scripts are never included in usage statistics and are never sent to Google.** We use these statistics only to improve the Service and not to identify you. For how Google handles this data, see [Privacy and Security in Firebase](https://firebase.google.com/support/privacy). You can reset or delete your advertising ID in your device settings.

**Ad-Removal Subscription (Google Play Billing)**  
The ad-removal subscription (renews monthly) is processed by Google Play Billing. Payment details such as your payment method, name, and billing address are handled by Google, and we do not receive them. To check whether you are subscribed, the app gets the purchase status (product and purchase token) from Google Play and keeps it only on your device.

- When you subscribe, Firebase Analytics sends the purchase (product, price, and currency) to Google as usage statistics.
- You can cancel the subscription or request a refund in Google Play Store > Payments & subscriptions.
- For how Google Play handles this data, see the [Google Privacy Policy](https://policies.google.com/privacy).

---

### 5. Your Rights and Deletion (GDPR · CCPA)

- You can edit or delete any script at any time in the app. Uninstalling the app also deletes the data stored on your device.
- Backups stored in your Google account can be deleted in your Google account settings.
- Advertising-related data can be managed by changing your consent or resetting your advertising ID as described in Section 4.
- You can ask us to delete the feedback you sent and your email address by writing to the email in Section 8. Even without a request, we delete them within one year after handling them.
- Your subscription and purchase history is managed by Google Play, where you can view and cancel it in Google Play Store > Payments & subscriptions.

**We do not sell personal information.**

---

### 6. Children's Privacy

The Service is not directed at children under 13. Parents or guardians with questions may contact us at the email below.

---

### 7. Changes to This Privacy Policy

We may update this policy from time to time. Any changes will be posted on this page.

---

### 8. Contact Us

If you have any questions about this Privacy Policy, please contact us at:

**moonkimvision@gmail.com**

</div>
