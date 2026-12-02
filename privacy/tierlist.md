---
layout: policy-bilingual
title_ko: "티어리스트 메이커 개인정보처리방침"
title_en: "Tier List Maker Privacy Policy"
title: "Tier List Maker Privacy Policy"
permalink: /privacy/tierlist/
date: 2026-12-02
lang: ko
---

<div class="lang-ko" markdown="1">

moonkimvision("회사", "저희")은 티어리스트 메이커 앱(이하 "서비스")을 무료로 제공합니다.

본 페이지는 서비스 이용 시 개인정보의 수집·이용·공개에 관한 정책을 안내합니다.  
서비스를 이용함으로써 본 정책에 동의하는 것으로 간주됩니다.

---

### 1. 수집하는 정보

**저희는 의견 보내기로 직접 보낸 내용을 빼면 개인정보를 직접 수집하지 않습니다.** 서비스에는 회원가입·로그인이 없고, 의견 보내기 외에는 회사 서버로 데이터를 보내지 않습니다. 다만 무료 서비스 운영을 위해 광고를 게재하며, 광고 제공업체(Google AdMob)가 아래 3항의 정보를 수집할 수 있습니다.

**사진 (사진 선택)**  
사용자가 티어리스트에 넣을 이미지를 직접 고른 경우에만, 고른 사진을 앱 안에 복사해 사용합니다. 사진은 **기기 내부 저장소에만 저장**되며 업로드·전송하지 않습니다.

**사진 앱에 저장 (WRITE_EXTERNAL_STORAGE, Android 10 이하)**  
완성한 티어리스트 이미지를 사용자의 사진 앱(갤러리)에 저장할 때 사용합니다.

**만든 티어리스트와 설정**  
티어리스트 내용, 이미지, 앱 설정은 기기 안에만 저장됩니다. 앱을 삭제하면 함께 삭제됩니다.

**공유**  
"공유"를 누르면 기기의 공유 화면이 열리고, 사용자가 고른 앱으로 이미지가 전달됩니다. 공유 대상과 내용은 전적으로 사용자가 선택합니다.

**의견 보내기**  
앱 안에서 의견을 보내면 쓴 내용, 선택해서 적은 이메일 주소, 앱 버전, 기기 모델, OS 버전, 언어 설정이 Google Firebase(Firestore) 서버로 전송되어 문의 확인과 답변, 앱 개선에만 쓰입니다. 기기나 사람을 알아볼 수 있는 식별자는 보내지 않습니다. 앱 개선 일감으로 삼을지 검토할 때는 쓴 내용이 AI 도구(Anthropic Claude)로 전달될 수 있습니다. 이때 이메일 주소와 전화번호는 가리고 보냅니다. 처리한 뒤 1년 안에 지웁니다.

**광고 제거 구독 (선택, Google Play 결제)**  
서비스는 광고 제거 월 구독(상품 ID `tierlist_remove_ads`, 월 자동 갱신)을 판매합니다. 구독은 원하는 사용자만 하는 선택 사항이며, 구독하지 않아도 모든 기능은 무료로 그대로 쓸 수 있습니다. 구독 결제는 Google Play 결제 시스템이 처리하며, 카드 번호 등 결제 정보는 Google이 처리하고 저희는 받지 않습니다. 앱은 Google Play 결제 라이브러리로 구독이 활성 상태인지(구매 내역)만 확인해 광고를 끄는 데 씁니다. 확인 결과(광고 숨김 여부)는 기기 안에만 저장하며, 회사 서버로 보내거나 따로 저장하지 않습니다. 구독 해지는 Google Play 스토어 > 결제 및 구독 > 구독에서 할 수 있습니다.

---

### 2. 템플릿 이미지 다운로드 (인터넷)

사용자가 게임·애니메이션 템플릿을 고르면, 캐릭터 이름과 이미지를 아래 공개 서버에서 내려받습니다.

- Riot Games Data Dragon (리그 오브 레전드) — ddragon.leagueoflegends.com
- valorant-api.com (발로란트)
- OverFast API (오버워치) — overfast-api.tekrop.fr
- OpenDota (도타 2) — api.opendota.com, Steam CDN
- PokeAPI 이미지 (포켓몬) — raw.githubusercontent.com
- AniList (애니메이션) — graphql.anilist.co

이 요청에는 개인정보가 포함되지 않습니다. 다만 일반적인 인터넷 통신처럼, 해당 서버가 요청 시 IP 주소·기기 언어 등 기술 정보를 받을 수 있으며 이는 각 서버 운영자의 정책을 따릅니다.

---

### 3. 광고와 이용 통계 (Google AdMob · Firebase Analytics)

서비스는 화면 하단 배너와 새 티어리스트를 만들 때 표시되는 전면 광고를 위해 Google AdMob을 사용합니다. Google은 광고 게재·성과 측정·부정 행위 방지를 위해 다음 정보를 수집·처리할 수 있습니다.

- 광고 ID 등 기기 식별자
- IP 주소와 이를 통한 대략적인 위치
- 기기·앱 정보, 광고 노출·클릭 기록, 비정상 종료 등 진단 정보

유럽경제지역(EEA)·영국·스위스 사용자에게는 처음 실행할 때 광고 개인정보 동의 화면이 표시되며, 설정의 "광고 개인정보 설정"에서 언제든지 선택을 바꿀 수 있습니다. 기기 설정에서 광고 ID를 재설정하거나 맞춤 광고를 끌 수도 있습니다.

Google의 데이터 처리 방식은 [Google 개인정보처리방침](https://policies.google.com/privacy)과 [Google 파트너 사이트·앱 데이터 사용 방식](https://policies.google.com/technologies/partner-sites)을 참고하십시오.

**이용 통계 (Google Firebase Analytics)**  
앱이 어떻게 쓰이는지 파악하고 개선하기 위해 Google Firebase Analytics를 사용합니다. 다음 정보가 Google로 전송됩니다.

- 앱 인스턴스 ID, 광고 ID 등 기기 식별자
- 앱 실행, 화면 이동, 사용 시간 같은 앱 사용 기록과 주요 기능을 사용했다는 사실(예: 이미지 저장·공유, 광고 제거 구독 시작·복원). 기능 이름만 보내고 내용과 결제 정보는 보내지 않습니다.
- 기기 모델, 운영체제 버전, 언어, 앱 버전, IP 주소로 추정한 국가·지역

**티어 리스트 내용과 이미지는 이용 통계에 들어가지 않으며 Google에 전달되지 않습니다.** 수집한 통계는 서비스 개선에만 쓰며 개인을 식별하는 데 쓰지 않습니다. Google의 처리 방식은 [Firebase 개인정보 보호 안내](https://firebase.google.com/support/privacy)를 참고하십시오. 기기 설정에서 광고 ID를 재설정하거나 삭제할 수 있습니다.

### 4. 그 밖의 제3자 서비스

3항의 광고와 이용 통계(Google) 외의 분석·추적 SDK는 없습니다. 광고 제거 구독의 결제는 1항에서 설명한 대로 Google Play 결제(Google)가 처리합니다.  
설정의 "문의하기"는 기기의 메일 앱을, "개인정보처리방침"은 브라우저를 엽니다.

의견 보내기로 보낸 내용은 1항에서 설명한 대로 Google Firebase에 저장되고 AI 도구(Anthropic Claude)로 전달될 수 있습니다.

---

### 5. 이용자의 권리 (GDPR · CCPA)

의견 보내기로 보낸 내용을 빼면 저희는 개인정보를 보유하지 않습니다. 보낸 의견의 열람·삭제는 아래 이메일로 요청할 수 있습니다. 광고와 관련된 데이터는 위 3항의 방법으로 동의를 바꾸거나 광고 ID를 재설정해 관리할 수 있습니다. 기기에 저장된 데이터는 앱 데이터를 지우거나 앱을 삭제하면 언제든지 삭제됩니다. 광고 제거 구독의 해지와 환불은 Google Play 스토어 > 결제 및 구독 > 구독에서 할 수 있으며, 기기에 저장된 광고 숨김 여부는 앱을 지우면 함께 지워집니다.

**저희는 개인정보를 판매하지 않습니다.**

---

### 6. 아동 개인정보 보호

본 서비스는 만 13세 미만 아동을 대상으로 하지 않으며, 저희는 의견 보내기로 직접 보낸 내용 외에는 누구의 개인정보도 직접 수집하지 않습니다. 궁금한 점이 있는 보호자는 아래 이메일로 연락해 주십시오.

---

### 7. 개인정보처리방침 변경

본 방침은 수시로 업데이트될 수 있습니다. 변경 사항은 이 페이지에 게시합니다.

---

### 8. 문의

개인정보처리방침에 관한 문의 사항은 아래로 연락해 주십시오.

**moonkimvision@gmail.com**

</div>

<div class="lang-en" markdown="1">

moonkimvision ("we," "us," or "our") provides the Tier List Maker app (the "Service") free of charge.

This page explains our policies on the collection, use, and disclosure of personal information when you use the Service.  
By using the Service, you agree to this policy.

---

### 1. Information Collection and Use

**Apart from feedback you choose to send, we do not collect personal information ourselves.** The Service has no sign-up or login, and apart from feedback it does not send data to our servers. To keep the Service free, it shows ads, and our ad provider (Google AdMob) may collect the information described in Section 3.

**Photos (photo picker)**  
Only when you choose images to add to a tier list, the selected photos are copied into the app. They are **stored only on your device** and are never uploaded or transmitted.

**Saving to Photos (WRITE_EXTERNAL_STORAGE, Android 10 and below)**  
Used to save your finished tier list image to your photo gallery.

**Your tier lists and settings**  
Tier list content, images, and app settings are stored only on your device and are deleted when you uninstall the app.

**Sharing**  
Tapping "Share" opens your device's share sheet and sends the image to the app you choose. What you share, and with whom, is entirely up to you.

**Send Feedback**  
When you send feedback in the app, what you write, the email address you choose to enter, the app version, device model, OS version, and language setting are sent to Google Firebase (Firestore) servers and are used only to review and respond to your inquiry and to improve the app. We do not send any identifier that could recognize your device or you. When we review whether to make your feedback an app improvement task, what you write may be sent to an AI tool (Anthropic Claude). Email addresses and phone numbers are masked before it is sent. We delete this information within one year after handling it.

**Remove Ads Subscription (optional, Google Play Billing)**  
The Service sells a monthly subscription that removes ads (product ID `tierlist_remove_ads`, renews automatically each month). The subscription is optional, and every feature stays free whether or not you subscribe. Payments are processed by Google Play Billing; card numbers and other payment details are handled by Google and are never received by us. The app uses the Google Play Billing Library only to check whether your subscription is active (purchase history) so it can turn off ads. The result (whether ads are hidden) is stored only on your device and is never sent to or stored on our servers. You can cancel the subscription in the Google Play Store under Payments & subscriptions > Subscriptions.

---

### 2. Template Image Downloads (Internet)

When you choose a game or anime template, character names and images are downloaded from these public servers:

- Riot Games Data Dragon (League of Legends) — ddragon.leagueoflegends.com
- valorant-api.com (VALORANT)
- OverFast API (Overwatch) — overfast-api.tekrop.fr
- OpenDota (Dota 2) — api.opendota.com, Steam CDN
- PokeAPI images (Pokémon) — raw.githubusercontent.com
- AniList (anime) — graphql.anilist.co

These requests contain no personal information. As with any internet request, these servers may receive technical information such as your IP address and device language, which is governed by each operator's own policy.

---

### 3. Advertising and Analytics (Google AdMob · Firebase Analytics)

The Service uses Google AdMob to show a banner at the bottom of the screen and a full-screen ad when you create a new tier list. Google may collect and process the following to serve and measure ads and to prevent fraud:

- Device identifiers such as the advertising ID
- IP address and approximate location derived from it
- Device and app information, ad impressions and clicks, and diagnostics such as crash logs

Users in the European Economic Area, the UK, and Switzerland are shown an ad privacy consent message on first launch and can change their choice at any time under "Ad privacy choices" in Settings. You can also reset your advertising ID or opt out of personalized ads in your device settings.

For how Google handles this data, see the [Google Privacy Policy](https://policies.google.com/privacy) and [How Google uses information from sites or apps that use our services](https://policies.google.com/technologies/partner-sites).

**Usage Statistics (Google Firebase Analytics)**  
We use Google Firebase Analytics to understand how the app is used and to improve it. The following is sent to Google:

- Device identifiers such as the app instance ID and the advertising ID
- App usage such as app opens, screen views, and time spent, and the fact that a main feature was used (for example, saving or sharing an image, or starting or restoring the remove ads subscription). Only the feature name is sent, never the content or any payment details.
- Device model, operating system version, language, app version, and country or region estimated from the IP address

**Your tier lists and images are never included in usage statistics and are never sent to Google.** We use these statistics only to improve the Service and not to identify you. For how Google handles this data, see [Privacy and Security in Firebase](https://firebase.google.com/support/privacy). You can reset or delete your advertising ID in your device settings.

### 4. Other Third-Party Services

Apart from the advertising and usage statistics (Google) in Section 3, the Service contains no other analytics or tracking SDKs. Payments for the remove ads subscription are processed by Google Play Billing (Google), as described in Section 1.  
"Contact us" in Settings opens your email app, and "Privacy Policy" opens your browser.

Feedback you send is stored on Google Firebase and may be passed to an AI tool (Anthropic Claude), as described in Section 1.

---

### 5. Your Rights (GDPR · CCPA)

Apart from feedback you send, we hold no personal information. To access or delete your feedback, contact us at the email below. Advertising-related data can be managed by changing your consent or resetting your advertising ID as described in Section 3. Data stored on your device can be deleted at any time by clearing the app's data or uninstalling the app. You can cancel or request a refund for the remove ads subscription in the Google Play Store under Payments & subscriptions > Subscriptions, and the ad-free status stored on your device is deleted when you uninstall the app.

**We do not sell personal information.**

---

### 6. Children's Privacy

The Service is not directed at children under 13, and apart from feedback people choose to send, we do not ourselves collect personal information from anyone. Parents or guardians with questions may contact us at the email below.

---

### 7. Changes to This Privacy Policy

We may update this policy from time to time. Any changes will be posted on this page.

---

### 8. Contact Us

If you have any questions about this Privacy Policy, please contact us at:

**moonkimvision@gmail.com**

</div>
