---
layout: policy-bilingual
title_ko: "가위바위보 챔피언 개인정보처리방침"
title_en: "RPS Champion Privacy Policy"
title: "RPS Champion Privacy Policy"
permalink: /privacy/rps-champion/
date: 2026-11-07
lang: ko
---

<div class="lang-ko" markdown="1">

moonkimvision("회사", "저희")은 가위바위보 챔피언 앱과 웹(이하 "서비스")을 무료로 제공합니다.

본 페이지는 서비스 이용 시 개인정보의 수집·이용·공개에 관한 정책을 안내합니다.  
서비스를 이용함으로써 본 정책에 동의하는 것으로 간주됩니다.

---

### 1. 수집하는 정보

**Google 계정 로그인 (Firebase Authentication)**  
서비스는 Google 계정으로만 로그인합니다. 로그인 시 Google로부터 다음 정보를 받습니다.

- Google 계정 이메일 주소, 이름, 프로필 사진 주소
- Firebase가 만드는 사용자 ID

이메일 주소는 로그인 확인에만 쓰며 **다른 사용자에게 보여주지 않습니다.**

**서비스 이용 중 만들어지는 정보**

- **프로필**: 닉네임, 프로필 사진 주소, 포인트, 응수권 수, 친구 코드, 가입·닉네임 변경 시각
- **대전 기록**: 낸 가위바위보 패와 순서, 승패, 상대, 대전 종류(시즌전·일반전·친구전), 시각, 점수 변화
- **시즌 기록**: 시즌별 점수(SP), 순위, 승·무·패, 받은 칭호와 배지
- **친구**: 친구 관계, 친구와의 상대 전적
- **초대 링크**: 링크로 보낸 도전의 코드와 상태
- **연습전 기록**: 봇과 대결한 기록과 일일 연습 포인트

**기기 권한**  
인터넷(INTERNET) 권한과, Android 앱의 광고를 위한 광고 ID(AD_ID) 권한만 사용합니다. 위치·연락처·사진·카메라·마이크 권한은 사용하지 않습니다.

**의견 보내기**  
앱 안에서 의견을 보내면 쓴 내용, 선택해서 적은 이메일 주소, 앱 버전, 기기 모델, OS 버전, 언어 설정이 Google Firebase(Firestore) 서버로 전송되어 문의 확인과 답변, 앱 개선에만 쓰입니다. 기기나 사람을 알아볼 수 있는 식별자는 보내지 않습니다. 앱 개선 일감으로 삼을지 검토할 때는 쓴 내용이 AI 도구(Anthropic Claude)로 전달될 수 있습니다. 이때 이메일 주소와 전화번호는 가리고 보냅니다. 처리한 뒤 1년 안에 지웁니다.

**광고 제거 구독 (선택, Google Play 결제)**  
Android 앱은 광고 제거 월 구독(상품 ID `remove_ads`, 월 자동 갱신)을 판매합니다. 구독은 원하는 사용자만 하는 선택 사항이며, 구독할 때만 구독 상태 확인을 위해 구매 내역(구매 토큰, 상품, 구매 상태)이 Google Play 결제로 처리됩니다. 카드 번호 등 결제 정보는 Google이 처리하며 저희는 받지 않습니다. 앱은 '광고 숨김 여부'만 기기 안에 저장하고 이 정보를 서버로 보내지 않습니다.

**이용 통계 (Google Firebase Analytics)**  
Android 앱은 앱이 어떻게 쓰이는지 파악하고 개선하기 위해 Google Firebase Analytics를 사용합니다. 화면 보기·앱 실행 같은 기본 사용 이벤트, 기기·앱 정보(기기 모델, OS 버전, 앱 버전, 언어), 앱 인스턴스 ID와, 구독했을 때 구매 이벤트(`in_app_purchase`: 상품, 금액, 통화)가 Google로 전송됩니다.

---

### 2. 이용 목적

- 로그인과 계정 식별, 닉네임 중복 방지
- 비동기 가위바위보 대전의 판정과 점수·포인트·응수권 관리
- 2주 단위 시즌 랭킹 산정과 칭호·배지 지급
- 친구 맺기, 친구전, 초대 링크 처리
- 부정 이용(같은 상대와의 반복 대전 등) 방지
- 의견 보내기로 받은 문의 확인과 답변, 앱 개선
- 광고 제거 구독 제공과 구독 상태 확인(구독 중 광고 숨김)
- 이용 통계와 구매 이벤트 분석을 통한 앱 개선

---

### 3. 다른 사용자에게 공개되는 정보

대전과 랭킹을 위해 아래 정보가 로그인한 다른 사용자에게 보입니다.

- 닉네임, 프로필 사진
- 시즌 점수·순위·전적, 칭호와 배지
- **최근 5경기에서 낸 패의 순서와 승패** (나중에 내는 사람이 참고하는 게임 규칙입니다)
- 친구 코드 (친구 추가에 사용)

아직 결과가 나지 않은 도전의 패는 서버에만 보관되며 **누구에게도 공개되지 않습니다.**  
초대 링크를 공유하면, 링크를 받은 사람은 로그인 전에도 보낸 사람의 닉네임과 최근 5경기를 볼 수 있습니다.

닉네임에 실명·연락처 등 개인정보를 쓰지 마십시오.

---

### 4. 처리 위탁 및 국외 이전 (Google Firebase · AdMob · Google Play 결제 · Firebase Analytics · Anthropic)

서비스는 Google LLC의 Firebase를 사용해 정보를 저장·처리합니다.

| 항목 | 내용 |
|---|---|
| 받는 자 | Google LLC (Firebase Authentication, Cloud Firestore, Cloud Functions, Firebase Hosting) |
| 이전 항목 | 1항의 모든 정보 |
| 목적 | 로그인, 데이터 저장, 대전 판정, 의견 확인 등 서비스 운영 |
| 장소 | 게임 데이터와 의견은 대한민국 서울 리전(asia-northeast3)에 저장되며, 로그인 처리는 미국 등 Google의 전 세계 서버에서 이루어질 수 있습니다 |
| 시기·방법 | 서비스 이용 시 네트워크를 통해 전송 |
| 보유 기간 | 6항과 같음 |

자세한 내용은 [Firebase 개인정보 보호](https://firebase.google.com/support/privacy)와 [Google 개인정보처리방침](https://policies.google.com/privacy)을 참고하십시오.

**의견 검토 (Anthropic Claude)**  
의견 보내기로 쓴 내용을 앱 개선 일감으로 삼을지 검토할 때 아래와 같이 국외로 이전될 수 있습니다.

| 항목 | 내용 |
|---|---|
| 받는 자 | Anthropic PBC (Claude) |
| 이전 항목 | 의견 보내기로 쓴 내용 (이메일 주소와 전화번호는 가림) |
| 목적 | 앱 개선 일감으로 삼을지 검토 |
| 장소 | 미국 등 Anthropic의 서버 |
| 시기·방법 | 저희가 의견을 검토할 때 네트워크를 통해 전송 |
| 보유 기간 | [Anthropic 개인정보처리방침](https://www.anthropic.com/legal/privacy)의 보관 기준을 따름 |

**광고 (Google AdMob)**  
Android 앱은 화면 하단 배너 광고를 위해 Google AdMob을 사용합니다(웹에는 광고가 없습니다). Google은 광고 게재·성과 측정·부정 행위 방지를 위해 다음 정보를 수집·처리할 수 있습니다.

- 광고 ID 등 기기 식별자
- IP 주소와 이를 통한 대략적인 위치
- 기기·앱 정보, 광고 노출·클릭 기록, 비정상 종료 등 진단 정보

유럽경제지역(EEA)·영국·스위스 사용자에게는 처음 실행할 때 광고 개인정보 동의 화면이 표시되며, 앱 화면 맨 아래의 "광고 개인정보 설정"에서 언제든지 선택을 바꿀 수 있습니다. 기기 설정에서 광고 ID를 재설정하거나 맞춤 광고를 끌 수도 있습니다.

Google의 데이터 처리 방식은 [Google 파트너 사이트·앱 데이터 사용 방식](https://policies.google.com/technologies/partner-sites)을 참고하십시오.

**광고 제거 구독과 이용 통계 (Google Play 결제 · Firebase Analytics)**  
Android 앱의 광고 제거 구독과 이용 통계는 아래와 같이 Google이 처리합니다.

| 항목 | 내용 |
|---|---|
| 받는 자 | Google LLC (Google Play 결제, Firebase Analytics) |
| 이전 항목 | 구매 내역(구매 토큰, 상품, 구매 상태), 기본 사용 통계와 구매 이벤트 |
| 목적 | 앱 기능(구독 상태 확인, 광고 숨김)과 분석 |
| 제3자 공유 | 하지 않음 (Google이 처리를 맡을 뿐 판매·공유하지 않음) |
| 장소 | 미국 등 Google의 전 세계 서버 |
| 시기·방법 | 구독할 때와 앱 사용 중 네트워크를 통해 전송 |
| 보유 기간 | [Google 개인정보처리방침](https://policies.google.com/privacy)의 보관 기준을 따름 |

- 구독 중에는 광고가 표시되지 않으며, 앱을 실행할 때마다 Google Play에서 구독 상태를 다시 확인합니다.
- 구독 해지와 환불은 Google Play 스토어 > 결제 및 구독 > 구독에서 할 수 있습니다.

**광고(AdMob)와 이용 통계(Firebase Analytics) 외의 분석·추적 도구는 사용하지 않으며, 개인정보를 판매하거나 제3자와 공유하지 않습니다. 광고 제거 구독 결제는 Google Play가 처리합니다.** 다만 의견 보내기로 보낸 내용은 위 표와 같이 AI 도구(Anthropic Claude)로 전달될 수 있습니다.

---

### 5. 공유 기능

결과·초대 링크 공유는 기기의 공유 화면(카카오톡, 문자 등)을 통해 이루어집니다. 무엇을 누구에게 보낼지는 사용자가 직접 고르며, 저희는 연락처나 공유 대상에 접근하지 않습니다.

---

### 6. 보관 기간과 계정 삭제

- 의견 보내기로 보낸 내용을 뺀 정보는 계정을 삭제할 때까지 보관합니다. 보낸 의견은 처리한 뒤 1년 안에 지웁니다.
- **계정 삭제**: 로그인한 Google 계정 이메일로 아래 주소에 "계정 삭제"를 요청해 주십시오. 확인 후 지체 없이(늦어도 30일 이내) 프로필·대전 기록·친구 정보·로그인 정보를 삭제합니다.
- 상대방의 전적에 남은 대전 결과와 지난 시즌의 최종 순위표는 게임 기록의 정확성을 위해 남기되, 닉네임과 프로필 사진을 지워 누구인지 알 수 없게 처리합니다.
- 기기에 저장된 '광고 숨김 여부'는 앱을 지우면 함께 지워집니다. 계정을 삭제해도 구독은 자동으로 해지되지 않으니 Google Play 스토어 > 결제 및 구독 > 구독에서 해지해 주십시오.

---

### 7. 이용자의 권리 (개인정보 보호법 · GDPR · CCPA)

이용자는 언제든지 자신의 개인정보 열람·정정·삭제·처리 정지를 요청할 수 있습니다. 닉네임은 앱에서 직접 바꿀 수 있고(30일에 한 번), 그 밖의 요청은 아래 이메일로 보내 주십시오. 광고와 관련된 데이터는 4항의 방법으로 동의를 바꾸거나 광고 ID를 재설정해 관리할 수 있습니다. 광고 제거 구독은 Google Play 스토어에서 언제든지 해지할 수 있습니다.

---

### 8. 안전성 확보 조치

- 모든 통신은 암호화(HTTPS)됩니다.
- 게임 데이터는 서버 함수를 통해서만 기록되며, 보안 규칙으로 다른 사용자의 비공개 정보(결과 전 패, 연습 기록 등)를 읽을 수 없게 막습니다.

---

### 9. 아동 개인정보 보호

본 서비스는 만 14세 미만 아동을 대상으로 하지 않습니다. 만 14세 미만 아동의 정보가 수집된 사실을 알게 되면 지체 없이 삭제합니다. 궁금한 점이 있는 보호자는 아래 이메일로 연락해 주십시오.

---

### 10. 개인정보처리방침 변경

본 방침은 수시로 업데이트될 수 있습니다. 변경 사항은 이 페이지에 게시합니다.

시행일: 2026년 12월 2일

---

### 11. 개인정보 보호책임자 및 문의

개인정보 보호책임자: moonkimvision  
개인정보처리방침에 관한 문의와 계정 삭제 요청은 아래로 연락해 주십시오.

**moonkimvision@gmail.com**

</div>

<div class="lang-en" markdown="1">

moonkimvision ("we," "us," or "our") provides the RPS Champion app and website (the "Service") free of charge.

This page explains our policies on the collection, use, and disclosure of personal information when you use the Service.  
By using the Service, you agree to this policy.

---

### 1. Information Collection and Use

**Sign in with Google (Firebase Authentication)**  
The Service uses Google sign-in only. When you sign in, we receive the following from Google:

- Your Google account email address, name, and profile photo URL
- A user ID created by Firebase

Your email address is used only to verify your sign-in and is **never shown to other users.**

**Information created while using the Service**

- **Profile**: nickname, profile photo URL, points, number of response tickets, friend code, and sign-up / nickname-change times
- **Match records**: the rock-paper-scissors throws you played and their order, results, opponent, match type (season, casual, friend), time, and score changes
- **Season records**: season score (SP), rank, wins/draws/losses, and titles and badges earned
- **Friends**: friend connections and head-to-head records
- **Invite links**: the code and status of challenges sent by link
- **Practice records**: matches against bots and daily practice points

**Device permissions**  
The Service uses only the INTERNET permission and, in the Android app, the advertising ID (AD_ID) permission for ads. It does not use location, contacts, photos, camera, or microphone permissions.

**Send Feedback**  
When you send feedback in the app, what you write, the email address you choose to enter, the app version, device model, OS version, and language setting are sent to Google Firebase (Firestore) servers and are used only to review and respond to your inquiry and to improve the app. We do not send any identifier that could recognize your device or you. When we review whether to make your feedback an app improvement task, what you write may be sent to an AI tool (Anthropic Claude). Email addresses and phone numbers are masked before it is sent. We delete this information within one year after handling it.

**Ad-Removal Subscription (Optional, Google Play Billing)**  
The Android app sells a monthly ad-removal subscription (product ID `remove_ads`, renews monthly). The subscription is optional. Only when you subscribe, your purchase history (purchase token, product, and purchase state) is processed by Google Play Billing to check your subscription status. Payment details such as your card number are handled by Google; we do not receive them. The app stores only whether ads should be hidden on your device and never sends this to a server.

**Usage Statistics (Google Firebase Analytics)**  
The Android app uses Google Firebase Analytics to understand how the app is used and to improve it. Basic usage events (such as screen views and app opens), device and app information (device model, OS version, app version, language), an app instance ID, and, if you subscribe, the purchase event (`in_app_purchase`: product, price, and currency) are sent to Google.

---

### 2. Purpose of Use

- Sign-in, account identification, and preventing duplicate nicknames
- Judging asynchronous rock-paper-scissors matches and managing scores, points, and response tickets
- Calculating two-week season rankings and awarding titles and badges
- Friend connections, friend matches, and invite links
- Preventing abuse (such as repeated matches against the same opponent)
- Reviewing and responding to feedback you send, and improving the app
- Providing the ad-removal subscription and checking its status (hiding ads while subscribed)
- Improving the app through usage statistics and purchase event analysis

---

### 3. Information Visible to Other Users

To make matches and rankings work, the following is visible to other signed-in users:

- Nickname and profile photo
- Season score, rank, record, titles, and badges
- **The order of throws and results of your last 5 matches** (this is a game rule that the player who moves second can study)
- Friend code (used to add friends)

The throws of a challenge that has not been answered yet are kept only on our servers and are **never shown to anyone.**  
If you share an invite link, anyone who opens it can see your nickname and last 5 matches, even before signing in.

Do not use your real name, contact details, or other personal information in your nickname.

---

### 4. Processors and International Transfer (Google Firebase · AdMob · Google Play Billing · Firebase Analytics · Anthropic)

The Service stores and processes information using Firebase by Google LLC.

| Item | Details |
|---|---|
| Recipient | Google LLC (Firebase Authentication, Cloud Firestore, Cloud Functions, Firebase Hosting) |
| Data | All information listed in Section 1 |
| Purpose | Running the Service: sign-in, data storage, match judging, reviewing feedback |
| Location | Game data and feedback are stored in the Seoul, South Korea region (asia-northeast3); sign-in may be processed on Google servers worldwide, including the United States |
| When and how | Transmitted over the network while you use the Service |
| Retention | As described in Section 6 |

For details, see [Privacy and Security in Firebase](https://firebase.google.com/support/privacy) and the [Google Privacy Policy](https://policies.google.com/privacy).

**Feedback Review (Anthropic Claude)**  
When we review whether to make your feedback an app improvement task, what you write may be transferred abroad as follows.

| Item | Details |
|---|---|
| Recipient | Anthropic PBC (Claude) |
| Data | What you write in Send Feedback (email addresses and phone numbers are masked) |
| Purpose | Reviewing whether to make it an app improvement task |
| Location | Anthropic servers, including in the United States |
| When and how | Transmitted over the network when we review the feedback |
| Retention | As set out in the [Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy) |

**Advertising (Google AdMob)**  
The Android app uses Google AdMob to show a banner ad at the bottom of the screen (the website has no ads). Google may collect and process the following to serve and measure ads and to prevent fraud:

- Device identifiers such as the advertising ID
- IP address and approximate location derived from it
- Device and app information, ad impressions and clicks, and diagnostics such as crash logs

Users in the European Economic Area, the UK, and Switzerland are shown an ad privacy consent message on first launch and can change their choice at any time with "Ad privacy settings" at the very bottom of the app screen. You can also reset your advertising ID or opt out of personalized ads in your device settings.

For how Google handles this data, see [How Google uses information from sites or apps that use our services](https://policies.google.com/technologies/partner-sites).

**Ad-Removal Subscription and Usage Statistics (Google Play Billing · Firebase Analytics)**  
In the Android app, the ad-removal subscription and usage statistics are processed by Google as follows.

| Item | Details |
|---|---|
| Recipient | Google LLC (Google Play Billing, Firebase Analytics) |
| Data | Purchase history (purchase token, product, and purchase state), basic usage statistics, and purchase events |
| Purpose | App functionality (checking subscription status, hiding ads) and analytics |
| Sharing with third parties | None (Google only processes it on our behalf; it is not sold or shared) |
| Location | Google servers worldwide, including the United States |
| When and how | Transmitted over the network when you subscribe and while you use the app |
| Retention | As set out in the [Google Privacy Policy](https://policies.google.com/privacy) |

- No ads are shown while you are subscribed, and the app checks your subscription again with Google Play each time it starts.
- You can cancel the subscription or request a refund in Google Play Store > Payments & subscriptions > Subscriptions.

**Apart from advertising (AdMob) and usage statistics (Firebase Analytics), we do not use analytics or tracking tools, and we do not sell or share personal information with third parties. Payments for the ad-removal subscription are processed by Google Play.** However, feedback you send may be passed to an AI tool (Anthropic Claude), as shown in the table above.

---

### 5. Sharing

Results and invite links are shared through your device's share sheet (messaging apps, SMS, etc.). You choose what to send and to whom; we do not access your contacts or share targets.

---

### 6. Retention and Account Deletion

- Apart from feedback you send, information is kept until you delete your account. Feedback is deleted within one year after handling.
- **Account deletion**: email us at the address below from the Google account you sign in with and ask to "delete my account." After verification, we will delete your profile, match records, friend data, and sign-in data without delay (within 30 days at most).
- Match results that remain in your opponents' histories and past seasons' final standings are kept for the accuracy of game records, but your nickname and profile photo are removed so you cannot be identified.
- The "hide ads" status stored on your device is deleted when you uninstall the app. Deleting your account does not cancel your subscription automatically; please cancel it in Google Play Store > Payments & subscriptions > Subscriptions.

---

### 7. Your Rights (PIPA · GDPR · CCPA)

You may request access to, correction of, deletion of, or suspension of processing of your personal information at any time. You can change your nickname in the app (once every 30 days); for other requests, contact us at the email below. Advertising-related data can be managed by changing your consent or resetting your advertising ID as described in Section 4. You can cancel the ad-removal subscription in the Google Play Store at any time.

---

### 8. Security

- All communication is encrypted (HTTPS).
- Game data is written only through server functions, and security rules prevent other users from reading your private information (such as unrevealed throws and practice records).

---

### 9. Children's Privacy

The Service is not directed at children under 14. If we learn that we have collected information from a child under 14, we will delete it without delay. Parents or guardians with questions may contact us at the email below.

---

### 10. Changes to This Privacy Policy

We may update this policy from time to time. Any changes will be posted on this page.

Effective date: December 2, 2026

---

### 11. Privacy Officer and Contact

Privacy officer: moonkimvision  
For questions about this Privacy Policy or to request account deletion, please contact us at:

**moonkimvision@gmail.com**

</div>
