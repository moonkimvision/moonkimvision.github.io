---
layout: policy-bilingual
title_ko: "중복 사진 정리: 비슷한 사진 지우고 저장공간 확보 개인정보처리방침"
title_en: "Duplicate Photo Cleaner: Clean Up Storage Privacy Policy"
title: "Duplicate Photo Cleaner: Clean Up Storage Privacy Policy"
permalink: /privacy/photo-clean/
date: 2026-12-05
lang: ko
---

<div class="lang-ko" markdown="1">

moonkimvision("회사", "저희")은 기기 안의 중복·비슷한 사진을 묶어 보여 주고, 사용자가 고른 사진·동영상을 시스템 휴지통으로 보내 저장공간을 비우는 앱 중복 사진 정리: 비슷한 사진 지우고 저장공간 확보(이하 "서비스")를 제공합니다. 서비스는 광고를 보여 주는 방식으로 무료 제공되며, 광고를 없애는 선택 구독(광고 제거, 앱 안 결제)이 있습니다. 정리 기능은 모두 무료입니다. 광고는 첫 화면 아래의 배너 광고와, 정리를 마친 뒤 결과 화면에서 [홈으로]를 누를 때 가끔 나오는 전면 광고뿐이며, 사진을 살펴보고 고르고 지우는 동안에는 전면 광고가 나오지 않습니다.

본 페이지는 서비스 이용 시 개인정보의 수집·이용·공개에 관한 정책을 안내합니다.  
서비스를 이용함으로써 본 정책에 동의하는 것으로 간주됩니다.

---

### 1. 수집하는 정보

**사진 스캔과 비교는 모두 기기 안에서만 이루어지며, 사진·동영상과 그 내용·파일 이름을 서버로 보내지 않습니다.** 서비스에는 회원가입·로그인이 없고, 계정도 없습니다. 저희는 사용자가 이메일로 보낸 문의를 빼면 개인정보를 직접 수집하지 않습니다. 다만 3항의 광고와 이용 통계를 위해 Google(AdMob·Firebase Analytics)이 기기 정보를 수집·처리할 수 있습니다.

**사진·동영상 접근 (기기 안에서만 처리)**  
중복·비슷한 사진을 찾고 큰 파일·스크린샷을 모아 보려면 사진·동영상 접근 권한이 필요합니다. 서비스는 사진·동영상의 크기, 날짜, 폴더, 파일 이름 같은 목록 정보와 이미지 내용을 읽어 기기 안에서 비교합니다. 스캔은 사용자가 시작할 때만 하며 백그라운드에서 몰래 하지 않습니다. Android 14 이상에서 "일부 사진만 허용"을 고르면 허용한 사진 안에서만 정리합니다. 권한은 기기 설정에서 언제든 끌 수 있습니다.

**삭제와 되돌리기 (시스템 휴지통)**  
서비스는 사용자가 고르고 시스템 확인 창에서 허용한 사진·동영상만 Android 시스템 휴지통으로 보냅니다. 휴지통에 보낸 항목은 30일 안에 앱의 "최근 지운 사진"이나 기기의 갤러리에서 되돌릴 수 있고, 그 뒤에는 Android가 완전히 지웁니다. 앱에는 바로 영구 삭제하는 기능이 없으며, 파일을 옮기거나 이름·날짜를 바꾸지 않습니다.

**기기에 저장되는 정보**  
다음 스캔을 빠르게 하기 위한 비교 값(이미지에서 계산한 해시와 선명도, 항목 번호·수정 시각·크기), 비운 용량과 정리 횟수, 광고 제거 구독 상태, 리뷰 요청·업데이트 안내와 광고를 보여 준 기록 같은 앱 설정은 기기 내부 저장소에만 저장됩니다. 이 정보는 저희 서버로 보내지 않습니다. 다만 2항의 Android 자동 백업이 켜져 있으면 사용자의 Google 계정 백업에 포함될 수 있습니다.

**의견 보내기**  
앱 안의 의견 보내기를 누르면 기기의 메일 앱이 열리고, 앱 이름·버전, 기기 모델, OS 버전, 언어 설정이 본문에 미리 적힙니다. 사용자가 확인하고 직접 보낼 때만 저희 이메일로 전달되며, 보낸 사람의 이메일 주소와 내용은 문의 확인과 답변, 앱 개선에만 쓰고 처리한 뒤 1년 안에 지웁니다. 앱 개선 일감으로 삼을지 검토할 때는 쓴 내용이 AI 도구(Anthropic Claude)로 전달될 수 있으며, 이때 이메일 주소와 전화번호는 가립니다.

**권한**  
- 사진·동영상 읽기(READ_MEDIA_IMAGES, READ_MEDIA_VIDEO, Android 14 부분 접근 READ_MEDIA_VISUAL_USER_SELECTED, Android 11~12는 READ_EXTERNAL_STORAGE): 위의 스캔·비교·정리
- 인터넷·네트워크 상태: 광고, 이용 통계, 결제, 업데이트 확인
- 결제(com.android.vending.BILLING): 광고 제거 구독
- 광고 ID(AD_ID): 광고와 이용 통계

모든 파일 접근(MANAGE_EXTERNAL_STORAGE)·접근성 권한과 위치·연락처·카메라·마이크 권한은 사용하지 않습니다.

---

### 2. 백업

**Android 자동 백업**  
기기에서 Google 백업이 켜져 있으면 Android 운영체제가 앱 설정과 비교 값을 사용자의 Google 계정에 백업합니다. 이 백업은 Google이 관리하며 저희는 접근할 수 없습니다. 기기 설정에서 백업을 끌 수 있습니다.

---

### 3. 제3자 서비스

**Google Play 결제 (광고 제거 구독)**  
서비스는 광고 제거 월 구독(상품 ID `photo_clean_remove_ads`, 매월 자동 갱신, 무료 체험 없음)을 판매합니다. 구독은 원하는 사용자만 하는 선택 사항이며, 구독하지 않아도 정리 기능은 모두 무료입니다. 결제는 Google Play가 처리하며, 결제 수단 등 결제 정보는 Google이 처리하고 저희는 받거나 저장하지 않습니다. 앱은 구독 여부(구매 내역)를 Google Play에서 확인해 광고를 끄는 데에만 사용합니다. 구독 관리·해지는 Google Play 앱의 결제 및 정기 결제 메뉴에서 할 수 있습니다. 자세한 내용은 [Google 개인정보처리방침](https://policies.google.com/privacy)을 참고해 주세요.

**광고 (Google AdMob)**  
서비스는 배너 광고와 전면 광고를 보여 주기 위해 Google AdMob 광고 SDK를 사용합니다. 전면 광고는 정리를 두 번 마친 뒤(세 번째 정리부터), 결과 화면에서 [홈으로]를 누를 때만, 앞선 전면 광고와 3분 이상 간격을 두고 나옵니다. Google은 맞춤 광고 또는 비맞춤 광고 제공, 광고 성과 측정, 부정 행위 방지를 위해 다음 정보를 수집·처리할 수 있으며, 이 정보는 광고 SDK를 통해 제3자인 Google에 제공됩니다.

- 광고 ID 등 기기 식별자
- IP 주소와 이를 통한 대략적인 위치
- 기기·앱 정보, 광고 노출·클릭 같은 앱 상호작용, 비정상 종료 등 진단 정보

사용자의 사진·동영상과 그 정보는 광고 요청에 사용되지 않으며 Google에 전달되지 않습니다. 맞춤 광고에 동의하지 않거나 맞춤 광고를 끄면 비맞춤 광고가 표시됩니다. 광고 제거 구독 중에는 광고를 요청하지 않습니다.

**광고 동의와 철회 (Google UMP)**  
유럽경제지역(EEA)·영국·스위스 등 동의가 필요한 지역의 사용자에게는 처음 실행할 때 Google UMP(사용자 메시징 플랫폼) 광고 개인정보 동의 화면이 표시되며, 동의 절차가 끝난 뒤에만 광고를 요청합니다. 동의를 철회하거나 선택을 바꾸려면 아래 방법을 이용해 주십시오.

- 앱 안 정보 화면의 '광고 개인정보 설정' 칸(동의가 필요한 지역에서만 보임)
- 기기 설정 > 앱 > 중복 사진 정리 > 저장공간에서 "데이터 지우기"를 누른 뒤 앱을 다시 실행하면 동의 화면이 다시 표시되어 새로 선택할 수 있습니다. 이때 기기에 저장된 앱 설정도 함께 지워집니다(사진·동영상은 지워지지 않습니다).
- 기기 설정(Google > 광고 또는 개인정보 보호 > 광고)에서 광고 ID를 재설정·삭제하거나 맞춤 광고를 끌 수 있습니다.
- 아래 문의 이메일로 요청하실 수도 있습니다.

Google의 데이터 처리 방식은 [Google 개인정보처리방침](https://policies.google.com/privacy)과 [Google 파트너 사이트·앱 데이터 사용 방식](https://policies.google.com/technologies/partner-sites)을 참고해 주세요.

**이용 통계 (Google Firebase Analytics)**  
앱이 어떻게 쓰이는지 파악하고 개선하기 위해 Google Firebase Analytics를 사용합니다. 다음 정보가 Google로 전송됩니다.

- 앱 인스턴스 ID, 광고 ID 등 기기 식별자
- 앱 실행, 화면 이동, 누른 버튼 이름과 주요 기능(스캔 시작, 사진 정리, 되돌리기, 광고 제거 구독·복원 등)을 사용했다는 사실 같은 앱 상호작용. 기능 이름만 보내고 사진, 파일 이름·경로·폴더, 파일 크기, 지운 용량·장수는 보내지 않습니다.
- 광고 제거 구독을 구매한 경우 구매 이벤트(상품, 가격, 통화)
- 기기 모델, 운영체제 버전, 언어, 앱 버전, IP 주소로 추정한 국가·지역

수집한 통계는 서비스 개선에만 쓰며 개인을 식별하는 데 쓰지 않습니다. Google의 처리 방식은 [Firebase 개인정보 보호 안내](https://firebase.google.com/support/privacy)를 참고하십시오.

**저희 다른 앱 소개**  
배너 자리에 저희가 만든 다른 앱을 소개하는 카드가 번갈아 나옵니다. 이미 설치한 앱은 소개하지 않으려고 기기에 해당 앱이 설치돼 있는지만 확인하며, 이 확인 결과는 기기 밖으로 보내지 않습니다. 카드를 누르면 Google Play의 해당 앱 페이지가 열리며, 카드를 보거나 누른 사실은 위 이용 통계로만 기록됩니다.

**앱 업데이트 확인과 리뷰 (Google Play)**  
새 버전이 있는지 Google Play 인앱 업데이트 기능으로 확인합니다. 이 확인은 Google Play가 처리합니다. 리뷰 안내에서 리뷰 남기기를 누르면 Google Play의 앱 페이지가 열립니다.

위 Google 서비스(결제·광고·이용 통계·업데이트 확인)와 1항의 의견 보내기(AI 도구 검토)에 정보가 제공되는 것을 제외하면, 저희는 사용자의 정보를 판매하거나 다른 제3자에게 제공하지 않습니다. 서비스에는 이 밖의 분석·추적 도구가 포함되어 있지 않습니다.

---

### 4. 이용자의 권리와 삭제 (GDPR · CCPA)

서비스에는 계정이 없고, 이메일로 보낸 의견을 빼면 저희 서버에 저장된 사용자 데이터도 없으므로, 기기에 저장된 정보는 아래 방법으로 직접 지울 수 있습니다.

- 앱을 삭제하거나 기기 설정 > 앱 > 중복 사진 정리 > 저장공간에서 "데이터 지우기"를 누르면 기기에 저장된 앱 설정과 비교 값이 모두 삭제됩니다.
- 시스템 휴지통에 보낸 사진·동영상은 앱을 삭제해도 휴지통에 남으며, 30일 안에 기기의 갤러리에서 되돌리거나 비울 수 있습니다.
- Google 계정에 저장된 백업은 Google 계정 설정에서 삭제할 수 있습니다.
- 구매 내역은 Google Play가 관리하며, 구독 해지와 환불은 Google Play 앱의 결제 및 정기 결제 메뉴에서 할 수 있습니다.
- 광고·이용 통계 관련 데이터는 기기 설정에서 광고 ID를 재설정하거나 맞춤 광고를 꺼서 관리할 수 있으며, 광고 동의 철회는 3항의 방법을 따릅니다.
- 보낸 의견은 처리한 뒤 1년 안에 지우며, 그 전에 열람·삭제를 원하면 아래 이메일로 요청할 수 있습니다.

그 밖의 문의나 요청은 아래 이메일로 보내 주십시오.

**저희는 개인정보를 판매하지 않습니다.**

---

### 5. 아동 개인정보 보호

본 서비스는 만 13세 미만 아동을 대상으로 하지 않습니다. 저희는 누구의 개인정보도 직접 수집하지 않습니다(1항의 이메일 의견 보내기와 3항의 Google 서비스 제외). 궁금한 점이 있는 보호자는 아래 이메일로 연락해 주십시오.

---

### 6. 개인정보처리방침 변경

본 방침은 수시로 업데이트될 수 있습니다. 변경 사항은 이 페이지에 게시합니다.

---

### 7. 문의

개인정보처리방침에 관한 문의 사항은 아래로 연락해 주십시오.

**moonkimvision@gmail.com**

</div>

<div class="lang-en" markdown="1">

moonkimvision ("we," "us," or "our") provides Duplicate Photo Cleaner: Clean Up Storage (중복 사진 정리, the "Service"), an app that groups duplicate and similar photos on your device and moves the photos and videos you pick to the system trash to free up storage. The Service is free, supported by ads, and offers an optional subscription that removes ads (Remove Ads, an in-app purchase). All cleanup features are free. The only ads are a banner ad at the bottom of the first screen and an occasional interstitial ad when you tap "Go home" on the result screen after cleaning; no interstitial ads are shown while you scan, pick, or delete photos.

This page explains our policies on the collection, use, and disclosure of personal information when you use the Service.  
By using the Service, you agree to this policy.

---

### 1. Information Collection and Use

**Photos are scanned and compared only on your device, and we never send your photos, videos, their contents, or file names to a server.** The Service has no sign-up or login and no accounts. Apart from inquiries you email to us, we do not directly collect any personal information. However, Google (AdMob and Firebase Analytics) may collect and process device information for ads and usage statistics (Section 3).

**Photo and video access (processed only on your device)**  
Finding duplicate and similar photos and listing large files and screenshots requires photo and video access. The Service reads list details such as size, date, folder, and file name, along with image contents, and compares them on your device. It scans only when you start a scan, never secretly in the background. On Android 14 and later, if you choose "Allow limited access", it cleans only within the photos you allowed. You can turn the permission off in your device settings at any time.

**Deleting and restoring (system trash)**  
The Service moves to the Android system trash only the photos and videos you pick and then allow in the system confirmation dialog. Trashed items can be restored within 30 days from the app's "Recently deleted" screen or your device's gallery; after that, Android deletes them permanently. The app has no function to delete permanently right away, and it never moves, renames, or re-dates files.

**Stored on your device**  
Comparison values that speed up the next scan (hashes and sharpness computed from images, with item ID, modified time, and size), freed space and cleanup count, your Remove Ads subscription status, and app settings such as records of review requests, update notices, and ads shown are stored only in your device's internal storage. They are not sent to our servers. However, if Android Auto Backup is on, they may be included in your Google account backup (Section 2).

**Send feedback**  
Tapping Send feedback in the app opens your device's email app, with the app name and version, device model, OS version, and language setting prefilled in the message. It reaches us only if you review and send it yourself. Your email address and message are used only to review and respond to your inquiry and to improve the app, and are deleted within one year after handling. When we review whether to make your feedback an app improvement task, what you write may be sent to an AI tool (Anthropic Claude), with email addresses and phone numbers masked.

**Permissions**  
- Photo and video reading (READ_MEDIA_IMAGES, READ_MEDIA_VIDEO, READ_MEDIA_VISUAL_USER_SELECTED for limited access on Android 14, READ_EXTERNAL_STORAGE on Android 11–12): the scanning, comparing, and cleanup above
- Internet and network state: ads, usage statistics, billing, and update checks
- Billing (com.android.vending.BILLING): the Remove Ads subscription
- Advertising ID (AD_ID): ads and usage statistics

The Service does not use all-files access (MANAGE_EXTERNAL_STORAGE) or accessibility permissions, or location, contacts, camera, or microphone permissions.

---

### 2. Backups

**Android Auto Backup**  
If Google backup is enabled on your device, Android backs up your app settings and comparison values to your Google account. Google manages this backup and we cannot access it. You can turn backup off in your device settings.

---

### 3. Third-Party Services

**Google Play Billing (Remove Ads subscription)**  
The Service sells a monthly, auto-renewing Remove Ads subscription (product ID `photo_clean_remove_ads`, no free trial). The subscription is optional; all cleanup features stay free without it. Google Play processes the payment; Google handles payment information such as your payment method, and we do not receive or store it. The app checks your subscription status (purchase history) with Google Play only to turn ads off. You can manage or cancel the subscription in the Google Play app under Payments & subscriptions. See the [Google Privacy Policy](https://policies.google.com/privacy) for details.

**Advertising (Google AdMob)**  
The Service uses the Google AdMob ads SDK to show banner ads and interstitial ads. Interstitial ads appear only from your third cleanup, only when you tap "Go home" on the result screen, and at least 3 minutes after the previous one. Google may collect and process the following to serve personalized or non-personalized ads, measure ad performance, and prevent fraud; this information is provided to Google, a third party, through the ads SDK.

- Device identifiers such as the advertising ID
- IP address and approximate location derived from it
- Device and app information, app interactions such as ad impressions and clicks, and diagnostics such as crash logs

Your photos, videos, and information about them are never used in ad requests or sent to Google. If you do not consent to or turn off personalized ads, non-personalized ads are shown. No ads are requested while you have the Remove Ads subscription.

**Ad consent and withdrawal (Google UMP)**  
Users in regions where consent is required, such as the European Economic Area, the UK, and Switzerland, are shown a Google UMP (User Messaging Platform) ad privacy consent screen on first launch, and ads are requested only after the consent step is complete. To withdraw consent or change your choice:

- Use the 'Ad privacy settings' (광고 개인정보 설정) item on the in-app Info screen (shown only where consent is required)
- Tap "Clear data" in your device's Settings > Apps > Duplicate Photo Cleaner (중복 사진 정리) > Storage and open the app again. The consent screen will be shown again so you can choose anew. Note that this also deletes the app settings stored on your device (your photos and videos are not deleted).
- In your device settings (Google > Ads, or Privacy > Ads), you can reset or delete your advertising ID or opt out of personalized ads.
- You can also contact us at the email below.

For how Google handles this data, see the [Google Privacy Policy](https://policies.google.com/privacy) and [How Google uses information from sites or apps that use our services](https://policies.google.com/technologies/partner-sites).

**Usage Statistics (Google Firebase Analytics)**  
We use Google Firebase Analytics to understand how the app is used and to improve it. The following is sent to Google:

- Device identifiers such as the app instance ID and advertising ID
- App interactions such as app launches, screen views, the names of buttons tapped, and the fact that key features were used (starting a scan, cleaning photos, restoring, subscribing to or restoring Remove Ads, and so on). Only feature names are sent; your photos, file names, paths, folders, file sizes, freed space, and photo counts are not.
- If you buy the Remove Ads subscription, the purchase event (product, price, currency)
- Device model, OS version, language, app version, and country/region estimated from your IP address

Statistics are used only to improve the Service and never to identify individuals. For how Google handles this data, see [Privacy and Security in Firebase](https://firebase.google.com/support/privacy).

**Our other apps**  
The banner area sometimes shows cards introducing other apps we make. To avoid showing apps you already have, the app checks only whether those apps are installed on your device, and this result never leaves your device. Tapping a card opens that app's Google Play page, and seeing or tapping a card is recorded only through the usage statistics above.

**App update checks and reviews (Google Play)**  
The app checks for new versions with Google Play's in-app update feature. This check is handled by Google Play. Tapping the review button in the review prompt opens the app's Google Play page.

Apart from the Google services above (billing, ads, usage statistics, and update checks) and feedback in Section 1 (AI tool review), we do not sell your information or provide it to any other third party. The Service contains no other analytics or tracking tools.

---

### 4. Your Rights and Deletion (GDPR · CCPA)

The Service has no accounts, and apart from feedback you email to us, we store no user data on our servers, so you can delete the information on your device yourself:

- Uninstalling the app, or tapping "Clear data" in your device's Settings > Apps > Duplicate Photo Cleaner (중복 사진 정리) > Storage, deletes all app settings and comparison values stored on your device.
- Photos and videos you sent to the system trash stay there even if you uninstall the app; within 30 days you can restore them or empty them in your device's gallery.
- Backups stored in your Google account can be deleted in your Google account settings.
- Purchase history is managed by Google Play; you can cancel or request a refund for the subscription in the Google Play app under Payments & subscriptions.
- Advertising and analytics data can be managed by resetting your advertising ID or turning off personalized ads in your device settings, and ad consent can be withdrawn as described in Section 3.
- Feedback is deleted within one year after handling; to access or delete it sooner, contact us at the email below.

For any other questions or requests, contact us at the email below.

**We do not sell personal information.**

---

### 5. Children's Privacy

The Service is not directed at children under 13. We do not ourselves collect personal information from anyone (except emailed feedback in Section 1 and the Google services in Section 3). Parents or guardians with questions may contact us at the email below.

---

### 6. Changes to This Privacy Policy

We may update this policy from time to time. Any changes will be posted on this page.

---

### 7. Contact Us

If you have any questions about this Privacy Policy, please contact us at:

**moonkimvision@gmail.com**

</div>
