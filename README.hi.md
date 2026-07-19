<div align="center">

<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest">
  <img src="assets/banner.svg" width="100%" alt="Riverwise AI पोकर कोच: सवाल 'मैं small blind से इतना ज़्यादा क्यों हारता हूं?', जिसका जवाब आपकी अपनी हैंड हिस्ट्री से मिलता है: हर 100 हैंड पर 38 bb, और तीन बार जो दिखाते हैं कि नुकसान कहां से हो रहा है">
</a>

<h1>Riverwise — Windows, macOS और Linux के लिए फ्री AI पोकर कोच</h1>

<p>
Riverwise Windows, macOS और Linux के लिए एक फ्री, ओपन-सोर्स AI पोकर हैंड एनालाइज़र है, जो खेलने के बाद आपकी अपनी हैंड हिस्ट्री से जुड़े सवालों का जवाब एक लोकल model से देता है।
</p>

<p>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest"><img src="https://img.shields.io/github/v/release/Clasponpierce/pokerwise-ai-trainer?style=flat-square&labelColor=111824&color=7dd3fc&label=release" alt="Riverwise का लेटेस्ट रिलीज़" height="20"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases"><img src="https://img.shields.io/github/downloads/Clasponpierce/pokerwise-ai-trainer/total?style=flat-square&labelColor=111824&color=28354a&label=downloads" alt="Riverwise के कुल download" height="20"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/stargazers"><img src="https://img.shields.io/github/stars/Clasponpierce/pokerwise-ai-trainer?style=flat-square&labelColor=111824&color=28354a" alt="GitHub पर Riverwise के स्टार" height="20"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-28354a?style=flat-square&labelColor=111824" alt="MIT लाइसेंस" height="20"></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-28354a?style=flat-square&labelColor=111824" alt="Windows, macOS और Linux" height="20">
<a href="https://github.com/DISCORD_INVITE"><img src="https://img.shields.io/badge/chat-Discord-28354a?style=flat-square&labelColor=111824" alt="Riverwise कम्युनिटी चैट" height="20"></a>
</p>

<p>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-Windows-7dd3fc?style=for-the-badge&labelColor=111824&logo=windows&logoColor=e8eef6" alt="Windows के लिए Riverwise AI पोकर कोच download करें" height="38"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-macOS-7dd3fc?style=for-the-badge&labelColor=111824&logo=apple&logoColor=e8eef6" alt="macOS के लिए Riverwise AI पोकर कोच download करें" height="38"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-Linux-7dd3fc?style=for-the-badge&labelColor=111824&logo=linux&logoColor=e8eef6" alt="Linux के लिए Riverwise AI पोकर कोच download करें" height="38"></a>
</p>

<p>
<a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.ar.md">العربية</a> · <b>हिन्दी</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.th.md">ไทย</a>
</p>

<img src="assets/gifs/ai-poker-coach-ask-question.gif" width="92%" alt="AI पोकर कोच डेमो: Riverwise में small blind के बारे में एक सवाल टाइप होता है और जवाब आता है, साथ में win rate, नुकसान कहां से हो रहा है इसका चार्ट और एक example हैंड">

</div>

आप सवाल वैसे ही टाइप करते हैं जैसे किसी कोच से पूछते। Riverwise जवाब के आंकड़े आपके अपने हैंड डेटाबेस से गिनता है, और आपके PC पर चल रहा एक language model उसे आसान शब्दों में लिखता है: सबसे पहले एक वाक्य, फिर एक चार्ट, और example के तौर पर आपका अपना एक हैंड। यह सेशन के बाद वाले घंटे के लिए एक **AI पोकर कोच** है। कोई overlay नहीं, कोई स्क्रीन रीडिंग नहीं, और हैंड के दौरान कोई सलाह नहीं।

<a id="at-a-glance"></a>
## एक नज़र में

| | |
|---|---|
| **यह क्या है** | एक desktop app, जो आपकी अपनी पोकर हैंड हिस्ट्री के बारे में आसान भाषा में पूछे गए सवालों का जवाब देता है |
| **कीमत और लाइसेंस** | MIT लाइसेंस के तहत फ्री और ओपन सोर्स। कोई अकाउंट नहीं, कोई ऐड नहीं, कोई पेड प्लान नहीं |
| **प्लेटफ़ॉर्म** | Windows 10 / 11 (x64), macOS 12+ (Apple Silicon और Intel), Linux x64 (AppImage और .deb) |
| **AI model** | एक लोकल GGUF model जो offline चलता है, या अपनी API key के साथ कोई भी OpenAI-compatible API |
| **आपका डेटा** | हैंड आपके कंप्यूटर पर एक SQLite फ़ाइल में रहते हैं। लोकल model के साथ कुछ भी कहीं नहीं भेजा जाता |
| **यह कब काम करता है** | खेलने के बाद। यह सेव की गई हैंड हिस्ट्री फ़ाइलें पढ़ता है, कभी पोकर क्लाइंट नहीं, और जब तक कोई सेशन अभी डिस्क पर लिखा जा रहा हो, सवाल वाला बॉक्स लॉक रहता है |
| **आपको क्या मिलता है** | एक साफ़ जवाब, एक चार्ट और एक example हैंड के साथ; आगे के सवाल; checklist के रूप में स्टडी प्लान; और हर जवाब के सोर्स |
| **ईमानदार सीमाएं** | AI गलत हो सकता है। Riverwise कोई solver नहीं है, और इसके आंकड़े उतने ही अच्छे हैं जितना आपका sample |
| **वर्ज़न** | 1.0.0 |

<a id="contents"></a>
## विषय-सूची

- [बारह सवाल जो आप पूछ सकते हैं](#twelve-questions)
- [एक जवाब किन हिस्सों से बनता है](#anatomy)
- [आंकड़े कहां से आते हैं](#sources)
- [लोकल model सेट करें](#local-model)
- [या अपनी API key इस्तेमाल करें](#api-key)
- [अपने हैंड इम्पोर्ट करें](#import)
- [पोकर रूम और उनके नियम](#rooms)
- [स्क्रीनशॉट](#screenshots)
- [Download और इंस्टॉल](#download)
- [जल्दी शुरू करें](#quick-start)
- [Riverwise और दूसरे विकल्प](#compare)
- [लोग इसे किस काम में लेते हैं](#use-cases)
- [अक्सर पूछे जाने वाले सवाल (FAQ)](#faq)
- [Roadmap](#roadmap)
- [किससे बना है](#built-with)
- [योगदान करें](#contributing)
- [लाइसेंस और डिस्क्लेमर](#licence)
- [ज़िम्मेदारी से खेलें](#responsible-play)

<a id="twelve-questions"></a>
## बारह सवाल जो आप पूछ सकते हैं

हर example के तीन हिस्से हैं: सवाल, जैसे आप उसे टाइप करेंगे; जवाब की पहली लाइनें; और जवाब किस डेटा से बना। आंकड़े स्क्रीनशॉट के पीछे वाले डेमो डेटाबेस से हैं (48,210 हैंड, ज़्यादातर NL50 six-max)। आपके आंकड़े आपके अपने होंगे।

### आपके leak के बारे में

**1 · "मैं small blind से इतना ज़्यादा क्यों हारता हूं?"**

> आपका small blind **हर 100 हैंड पर 38 bb** गंवाता है। आपके stakes पर जीतने वाले खिलाड़ी लगभग 22 गंवाते हैं। फ़र्क दो आदतों से है: आप हर पांच में से एक हैंड limp करते हैं, और जब कोई आपको re-raise करता है तो आप बहुत ज़्यादा fold करते हैं।

<sub>NL50 पर small blind के 6,120 हैंड से बना · model ने इनमें से 40 पढ़े · चार्ट: limp वाले पॉट −14, re-raise पर fold −11, बाकी सब −13</sub>

<img src="assets/screenshots/ai-poker-coach-ask-your-hands.png" width="100%" alt="Riverwise में AI पोकर कोच का जवाब: small blind हर 100 हैंड पर 38 bb गंवाता है, limp वाले पॉट, re-raise पर fold और बाकी सब का बार चार्ट, और replay के लिए एक typical K9 हैंड">

**2 · "क्या मैं river पर बहुत ज़्यादा call करता हूं?"**

> हां, बड़ी बेट के ख़िलाफ़। पॉट के तीन-चौथाई या उससे बड़ी पिछली 68 river बेट में से आपने 37 call कीं और उनमें से 10 जीतीं, यानी 27%। इस साइज़ की बेट पर break even के लिए कम से कम 30% चाहिए (यही इसके पॉट ऑड्स हैं)।

<sub>पिछले 30 दिनों से बना · river पर आपके सामने आई हर बेट, साइज़ के हिसाब से ग्रुप की गई</sub>

**3 · "मेरा पैसा कहां जा रहा है?"**

> दो सीटें पैसा गंवाती हैं। small blind −38 पर है और big blind हर 100 हैंड पर −40 bb पर; बाकी चार सीटें +5 से +34 के बीच जीतती हैं। कुल मिलाकर आप हर 100 हैंड पर −2 bb पर हैं।

<sub>NL50 पर 36,720 हैंड से बना, सीट के हिसाब से बांटा गया</sub>

**4 · "जब कोई मुझे re-raise करता है, क्या मैं बहुत ज़्यादा fold करता हूं?"**

> हां। 660 re-raise में से 449 पर आपने fold किया, यानी 68%। आपके डेटाबेस में जीतने वाले regulars लगभग 55% fold करते हैं। सबसे बुरा हाल small blind से है, 73%।

<sub>NL50 पर आपके open किए हर पॉट से बना · उन regulars से तुलना जिन पर आपके पास 1,500 या ज़्यादा हैंड हैं</sub>

### एक सेशन के बारे में

**5 · "कल रात के सेशन का हैंड रिव्यू करो।"**

> 412 हैंड, all-in वाली किस्मत हटाने के बाद 18.6 bb नीचे। तीन river call ने मिलकर 31 bb गंवाए; बाकी 409 हैंड ने 12.4 bb कमाए। पहले वे तीन हैंड खोलिए।

<sub>NL50 पर 26 नवंबर के सेशन से बना · तीन हैंड साथ में</sub>

**6 · "यह बदकिस्मती थी या खराब खेल?"**

> ज़्यादातर किस्मत। आपने favourite होते हुए पांच बार पैसा अंदर डाला और दो बार जीते, जो ऐसे spots की औसत कमाई से 61 bb कम है। इसे हटा दें तो हफ़्ता थोड़ा प्लस में है।

<sub>पिछले 7 दिनों से बना · all-in पॉट जिनमें पत्ते दिखाए गए</sub>

**7 · "क्या लंबे सेशन के आख़िर में मैं खराब खेलता हूं?"**

> हां, लगभग 90 मिनट के बाद। आपके पहले 90 मिनट हर 100 हैंड पर +3.1 bb पर चलते हैं और उसके बाद सब कुछ −9.4 पर। देर में आप ज़्यादा हैंड भी खेलते हैं: 22% से बढ़कर 27%।

<sub>सभी सेशन से बना, 90 मिनट के निशान पर बांटा गया</sub>

### एक हैंड के बारे में

**8 · "क्या मैंने यह हैंड खराब खेला?"**

> गलती पहली चाल में है। **3 bb तक raise करें या fold करें**; limp की वजह से ही आपके 12.5 bb गए। limp के बाद big blind raise करता है और आप बाकी हैंड out of position ऐसे हैंड के साथ खेलते हैं जो शायद ही कभी one pair से ज़्यादा बनाता है।

<sub>एक हैंड से बना, 22 नवंबर को small blind में K♦ 9♣ · जैसा खेला गया −12.5 bb, flop से पहले fold −0.5 bb</sub>

<img src="assets/screenshots/ai-poker-hand-analyzer-one-hand.png" width="100%" alt="AI पोकर हैंड एनालाइज़र: Riverwise एक हैंड को street by street समझाता है, small blind में K9, limp फिर call फिर fold, और गंवाए गए 12.5 bb की तुलना flop से पहले fold से करता है">

**9 · "इस जैसे और हैंड ढूंढो।"**

> 37 और: small blind, कमज़ोर kicker के साथ king या queen, एक limp, फिर raise पर call। इन सबने मिलकर 204 bb गंवाए।

<sub>small blind के उन्हीं 6,120 हैंड से बना, इसी लाइन के लिए खोजा गया</sub>

### आगे क्या करें

**10 · "मेरे लिए एक स्टडी प्लान बनाओ।"**

> दो हफ़्ते, पांच स्टेप। **limp से शुरू करें**: यह आपको सबसे महंगा पड़ता है और इसे ठीक करना सबसे आसान है।

<sub>ऊपर वाले small blind जवाब से बना · प्लान एक checklist है, और हर इम्पोर्ट के बाद Riverwise वे स्टेप ख़ुद टिक कर देता है जिन्हें वह जांच सकता है</sub>

<img src="assets/gifs/ai-poker-study-plan.gif" width="100%" alt="AI से पोकर स्टडी प्लान: Riverwise में 'मेरे लिए एक स्टडी प्लान बनाओ' वाली follow-up चिप पांच स्टेप की checklist बन जाती है और पहला स्टेप टिक हो जाता है">

**11 · "क्या मैं NL100 पर जाने के लिए तैयार हूं?"**

> अभी नहीं। NL50 पर 36,720 हैंड में आप हर 100 हैंड पर −2 bb पर हैं। अगर small blind को −22 तक ले आएं, जितना जीतने वाले खिलाड़ी कर लेते हैं, तो आप लगभग +0.7 पर होंगे। प्लान पूरा करने के बाद फिर से पूछिए।

<sub>NL50 पर 36,720 हैंड से बना · ऊपर वाला small blind आंकड़ा और सीट टेबल</sub>

**12 · "पिछले महीने से क्या बदला?"** (चार हफ़्ते बाद पूछा गया)

> दो चीज़ें। अब आप small blind से 20% की जगह 6% बार limp करते हैं, और वह सीट अब हर 100 हैंड पर 38 की जगह 29 bb गंवाती है। river पर आपकी calling वैसी की वैसी है।

<sub>पिछले चार हफ़्तों की उससे पहले के चार हफ़्तों से तुलना करके बना</sub>

एक सवाल जिसका यह जवाब नहीं देगा: *"इस हैंड में मुझे अभी क्या करना चाहिए?"* Riverwise किसी हैंड को तब तक देखता ही नहीं जब तक सेशन ख़त्म न हो जाए। देखें [पोकर रूम और उनके नियम](#rooms)।

<a id="anatomy"></a>
## एक जवाब किन हिस्सों से बनता है

हर जवाब में एक ही क्रम में वही पांच हिस्से होते हैं, ताकि आप उसे कुछ सेकंड में पढ़ सकें।

1. **सबसे पहले एक वाक्य।** वह नंबर जिसके बारे में आपने पूछा, बड़े अक्षरों में: *"आपका small blind हर 100 हैंड पर 38 bb गंवाता है।"*
2. **वजह, दो छोटे पॉइंट में।** आदतें, आसान शब्दों में। stats के short forms नहीं, जब तक आप ख़ुद उन्हें पहले इस्तेमाल न करें।
3. **एक चार्ट।** ज़्यादा से ज़्यादा तीन बार। जो दो मायने रखते हैं वे रंगीन हैं, बाकी ग्रे।
4. **आपका एक हैंड।** आपके अपने डेटाबेस से एक typical example, Replay लिंक के साथ।
5. **आगे क्या पूछें।** तीन follow-up चिप, जैसे *"इसकी जगह मुझे कितना raise करना चाहिए?"* या *"मेरे लिए एक स्टडी प्लान बनाओ"*।

सवाल बाईं ओर की लिस्ट में बने रहते हैं, इसलिए small blind वाली बातचीत अगले महीने भी वहीं मिलेगी जब आप पूछेंगे कि क्या बदला।

<a id="sources"></a>
## आंकड़े कहां से आते हैं

language model समझाने में अच्छा है और गिनने में कमज़ोर। Riverwise इन दोनों कामों को अलग रखता है।

1. आपका सवाल filters में बदला जाता है: सीट, stakes, तारीख़ें, स्थिति।
2. Riverwise आपके डेटाबेस से आम queries के ज़रिए आंकड़े गिनता है। यह हिस्सा model नहीं करता।
3. filters से मेल खाने वाले ज़्यादा से ज़्यादा 40 हैंड चुने जाते हैं, जिन्हें model पूरा पढ़ता है।
4. model को आंकड़े और वे हैंड मिलते हैं, और वह जवाब लिखता है।

किसी भी जवाब के नीचे **सोर्स** (Sources) खोलें और देखें कि ठीक-ठीक क्या इस्तेमाल हुआ: कितने हैंड गिने गए, model ने कितने पढ़े, कौन से filters लगे, और कितने हैंड online भेजे गए (लोकल model के साथ शून्य)।

<img src="assets/screenshots/ai-poker-answer-sources-hands-used.png" width="100%" alt="Riverwise में AI पोकर जवाब के सोर्स: small blind के 6,120 हैंड गिने गए, model ने 40 हैंड पढ़े, 0 हैंड online भेजे गए, साथ में filters और तीन हैंड">

**AI गलत हो सकता है।** गिनती बिल्कुल सही है, क्योंकि वह गिनी गई है। समझाने वाला हिस्सा और सलाह एक model लिखता है और वे गलत हो सकते हैं, सबसे ज़्यादा तब जब sample छोटा हो। जब कोई filter 500 से कम हैंड से मेल खाता है, तो जवाब अपनी पहली लाइन में ही यह बता देता है। "आपके stakes पर जीतने वाले खिलाड़ी" जैसी तुलनाएं सिर्फ़ आपके अपने डेटाबेस के विरोधियों से होती हैं: कोई shared डेटाबेस नहीं, कोई datamined हैंड नहीं, कोई solver नहीं।

<a id="local-model"></a>
## लोकल model सेट करें

लोकल model डिफ़ॉल्ट है। यह आपके अपने कंप्यूटर पर चलता है, download के बाद इंटरनेट नहीं चाहिए, और आपके हैंड कभी मशीन से बाहर नहीं जाते।

1. **मॉडल** (Model) खोलें (विंडो के ऊपर दाईं ओर वाली pill)।
2. **लोकल मॉडल** (Local model) चुना रहने दें। starter model download करें (लगभग 4.9 GB), या **दूसरी GGUF फ़ाइल इस्तेमाल करें** (Use another GGUF file) चुनें और पहले से मौजूद कोई model लें।
3. सवाल पूछें। पहला जवाब धीमा आता है क्योंकि model को load होना होता है।

Riverwise लोकल GGUF models के साथ काम करता है। इस format का कोई भी instruct model चलना चाहिए; बड़े models बेहतर जवाब लिखते हैं और ज़्यादा मेमोरी लेते हैं।

| आपका कंप्यूटर | कितने साइज़ का model चलेगा | क्या उम्मीद रखें |
|---|---|---|
| 8 GB RAM, ग्राफ़िक्स कार्ड नहीं | 3–4B, 4-bit (लगभग 2.5 GB) | छोटे जवाब, धीमा लेकिन काम चलाऊ |
| 16 GB RAM, ग्राफ़िक्स कार्ड नहीं | 7–9B, 4-bit (लगभग 5 GB) | डिफ़ॉल्ट। एक सेकंड में कुछ शब्द |
| 8 GB या ज़्यादा वाला ग्राफ़िक्स कार्ड | 7–9B, 4-bit या 6-bit | तेज़ |
| 16 GB या ज़्यादा वाला ग्राफ़िक्स कार्ड | 12–14B और ऊपर | तेज़, सबसे अच्छी explanations के साथ |

ये मोटा अंदाज़ा हैं, benchmark नहीं। मॉडल स्क्रीन आपकी मशीन पर असली स्पीड दिखाती है।

<img src="assets/gifs/local-llm-or-api-key-switch.gif" width="100%" alt="पोकर के लिए लोकल LLM: Riverwise को offline चलने वाले लोकल GGUF model और आपकी अपनी OpenAI-compatible API key के बीच स्विच करना">

<a id="api-key"></a>
## या अपनी API key इस्तेमाल करें

अगर आपका कंप्यूटर लोकल model के लिए बहुत धीमा है, या आप बड़ा model चाहते हैं, तो Riverwise को किसी ऐसी API से जोड़ दें जिसके पैसे आप पहले से दे रहे हैं। यह OpenAI-compatible APIs के साथ काम करता है, आपके अपने नेटवर्क पर चल रहे सर्वर समेत।

1. **मॉडल** (Model) खोलें और **आपकी अपनी API key** (Your own API key) चुनें।
2. endpoint (जैसे `https://api.example.com/v1`), model का नाम और अपनी key डालें। key ऑपरेटिंग सिस्टम के keychain में सेव होती है, किसी फ़ाइल में नहीं।
3. पहले की तरह पूछें। ऊपर वाली pill पर अब *Your API key · online* लिखा आता है।

उस provider को क्या भेजा जाता है: आपका सवाल, गिने हुए आंकड़े, और टेक्स्ट के रूप में ज़्यादा से ज़्यादा 40 हैंड, जिनमें screen names की जगह सीट के लेबल होते हैं। क्या नहीं भेजा जाता: आपका डेटाबेस, सवाल से बाहर के आपके नतीजे, और जब आप कुछ नहीं पूछ रहे तब कुछ भी नहीं। पैसे आप सीधे अपने provider को देते हैं; Riverwise न कुछ जोड़ता है, न कुछ लेता है।

<a id="import"></a>
## अपने हैंड इम्पोर्ट करें

Riverwise वे हैंड हिस्ट्री टेक्स्ट फ़ाइलें पढ़ता है जो आपका पोकर क्लाइंट डिस्क पर सेव करता है।

1. **आपके हैंड** (Your hands) खोलें (बाईं पट्टी के नीचे हैंड की गिनती)।
2. वह फ़ोल्डर चुनें जहां आपका क्लाइंट हैंड हिस्ट्री सेव करता है, या फ़ाइलें विंडो में ड्रॉप करें।
3. फिर छोड़ दें। Riverwise फ़ोल्डर पर नज़र रखता है और हर सेशन को तब इम्पोर्ट करता है जब उसकी फ़ाइल 10 मिनट तक शांत रहे, इसलिए सेशन ख़त्म होने के बाद दिखता है, उसके दौरान नहीं। जब तक किसी watched फ़ोल्डर की फ़ाइल अभी लिखी जा रही है, सवाल वाला बॉक्स लॉक रहता है: खेलते समय कोई जवाब नहीं।

<img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Riverwise में पोकर हैंड हिस्ट्री इम्पोर्ट: PokerStars और Winamax के watched फ़ोल्डर, ड्रॉप की गई फ़ाइलें, डेटाबेस में 48,210 हैंड और हैंड हिस्ट्री फ़ाइलों के लिए ड्रॉप एरिया">

वर्ज़न 1.0.0 PokerStars, Winamax, iPoker, 888poker और WPN टेक्स्ट format में No-Limit Hold'em cash game की हैंड हिस्ट्री पढ़ता है। टूर्नामेंट और Omaha [roadmap](#roadmap) पर हैं।

<a id="rooms"></a>
## पोकर रूम और उनके नियम

Riverwise सेशन के बाद की पढ़ाई का tool है। यह पोकर क्लाइंट की विंडो या मेमोरी नहीं पढ़ता, टेबल के ऊपर कुछ नहीं दिखाता, और हैंड के दौरान कोई सलाह नहीं देता। यह सेव की गई फ़ाइलों से काम करता है और क्लाइंट के साथ कुछ नहीं चलता, जो किसी भी पोकर tool के लिए सुरक्षित डिफ़ॉल्ट है।

फिर भी आप क्या इस्तेमाल कर सकते हैं यह रूम ही तय करते हैं, उनके नियम अलग-अलग हैं, और बदलते रहते हैं। यह लिखते समय (2026 के आख़िर में):

| रूम या नेटवर्क | क्लाइंट के साथ third-party tools | Riverwise के लिए इसका मतलब |
|---|---|---|
| GGPoker | सभी third-party software पर बैन है; 1 दिसंबर 2026 से क्लाइंट इसे detect करता है | खेलते समय इसे कभी खुला न रखें। बाद में export किए गए अपने हैंड बाहरी software से पढ़ सकते हैं या नहीं, यह रूम ही बताएगा |
| PokerStars | सिर्फ़ उसकी published लिस्ट वाले tools की इजाज़त है। Riverwise नया है और उस लिस्ट में नहीं है | Riverwise खोलने से पहले क्लाइंट बंद करें, और पहले लिस्ट देख लें |
| CoinPoker | HUD, trackers, solvers और trainers पर बैन है (जून 2026 से) | GGPoker जैसा ही |
| WPT Global | सभी third-party software मना है | GGPoker जैसा ही |
| partypoker | tracker HUD पर बैन है और हैंड हिस्ट्री सीमित है | हो सकता है आपके पास इम्पोर्ट करने को कुछ न हो |
| Winamax, iPoker, 888poker, WPN / ACR | बताया जाता है कि trackers की इजाज़त है। हम किसी official पेज पर इसकी पुष्टि नहीं कर पाए | सेशन के बाद की पढ़ाई कम जोखिम वाला मामला है। फिर भी चेक करें |

कोई भी tool इस्तेमाल करने से पहले, यह वाला भी, रूम के अपने नियम पढ़ें। और जो हैंड आप अभी खेल रहे हैं, उसे Riverwise या किसी दूसरे असिस्टेंट में टाइप न करें: यह real-time assistance है, और लगभग हर रूम इस पर बैन लगाता है।

<a id="screenshots"></a>
## स्क्रीनशॉट

<table>
<tr>
<td width="50%"><img src="assets/screenshots/ai-poker-coach-ask-your-hands.png" width="100%" alt="Riverwise की पूछें स्क्रीन: small blind के नुकसान पर AI पोकर कोच का जवाब"><br><sub><b>पूछें।</b> एक सवाल, एक जवाब।</sub></td>
<td width="50%"><img src="assets/screenshots/ai-poker-study-plan-checklist.png" width="100%" alt="Riverwise की प्लान स्क्रीन: पांच स्टेप की checklist के रूप में AI पोकर स्टडी प्लान"><br><sub><b>प्लान।</b> स्टडी प्लान जिसे आप टिक करते जाएं।</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/ai-poker-hand-analyzer-one-hand.png" width="100%" alt="Riverwise की हैंड स्क्रीन: AI से एक पोकर हैंड का street by street एनालिसिस"><br><sub><b>हैंड।</b> एक हैंड, street by street।</sub></td>
<td><img src="assets/screenshots/ai-poker-answer-sources-hands-used.png" width="100%" alt="Riverwise की सोर्स स्क्रीन: गिने गए हैंड, model के पढ़े हैंड और इस्तेमाल हुए filters"><br><sub><b>सोर्स।</b> जवाब में क्या इस्तेमाल हुआ।</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Riverwise की इम्पोर्ट स्क्रीन: पोकर हैंड हिस्ट्री फ़ोल्डर और ड्रॉप एरिया"><br><sub><b>आपके हैंड।</b> फ़ोल्डर और फ़ाइलें।</sub></td>
<td><img src="assets/screenshots/local-llm-poker-model-or-api-key.png" width="100%" alt="Riverwise की मॉडल स्क्रीन: offline चलने वाला लोकल LLM या आपकी अपनी API key, प्राइवेसी की जानकारी के साथ"><br><sub><b>मॉडल।</b> लोकल, या आपकी अपनी key।</sub></td>
</tr>
</table>

<a id="download"></a>
## Download और इंस्टॉल

| सिस्टम | Download | इंस्टॉल |
|---|---|---|
| **Windows 10 / 11** (x64) | [Riverwise-Setup-1.0.0-x64.exe](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) · [portable zip](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | installer चलाएं, या zip खोलकर `Riverwise.exe` शुरू करें |
| **macOS 12+** (Apple Silicon और Intel) | [Riverwise-1.0.0-universal.dmg](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | disk image खोलें और Riverwise को Applications में ड्रैग करें |
| **Linux** (x64) | [AppImage](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) · [.deb](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | AppImage पर `chmod +x` चलाकर उसे खोलें, या `sudo apt install ./riverwise_1.0.0_amd64.deb` |

checksums [releases पेज](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest) पर `SHA256SUMS.txt` में हैं।

**सिस्टम की ज़रूरतें**

- 64-bit सिस्टम: Windows 10 या 11, macOS 12 या नया, या कोई मौजूदा Linux distribution।
- लोकल model के लिए कम से कम 8 GB RAM; 16 GB आरामदायक है। ग्राफ़िक्स कार्ड ज़रूरी नहीं।
- app के लिए लगभग 400 MB डिस्क, और model फ़ाइल के लिए 2.5 से 9 GB।
- इंटरनेट सिर्फ़ model download, API मोड और रोज़ के update चेक के लिए, जिसे app मेन्यू में बंद किया जा सकता है।

<a id="quick-start"></a>
## जल्दी शुरू करें

1. **Riverwise इंस्टॉल करें** और **आपके हैंड** (Your hands) खोलें। उसे वह फ़ोल्डर दें जहां आपका पोकर क्लाइंट हैंड हिस्ट्री सेव करता है।
2. **model चुनें।** starter model download करें, अपनी GGUF फ़ाइल चुनें, या API key डालें।
3. **पूछें।** *"मेरा पैसा कहां जा रहा है?"* से शुरू करें और जवाब के नीचे वाली चिप्स के साथ आगे बढ़ें।

<a id="compare"></a>
## Riverwise और दूसरे विकल्प

यह लिखते समय (2026 के आख़िर में)। प्रोडक्ट बदलते रहते हैं; फ़ैसला करने से पहले उनकी अपनी साइट देख लें।

| | Riverwise | GTO Wizard (एनालिसिस और AI फ़ीचर) | कोई आम chatbot जिसमें हैंड paste किए जाएं |
|---|---|---|---|
| आपका पूरा हैंड डेटाबेस पढ़ता है | ✅ आपके कंप्यूटर पर | जो हैंड आप सर्विस पर upload करें | सिर्फ़ जो आप paste करें |
| आंकड़े डेटा से गिने जाते हैं, model नहीं लिखता | ✅ | ✅ solver पर आधारित | ❌ |
| solver लेवल की strategy | ❌ solver नहीं है | ✅ | ❌ |
| offline चलता है | ✅ लोकल model के साथ | ❌ web सर्विस | chatbot पर निर्भर |
| ओपन सोर्स | ✅ MIT | ❌ | chatbot पर निर्भर |
| कीमत | फ्री | पेड, फ्री प्लान के साथ | फ्री या पेड |

अगर आप जानना चाहते हैं कि किसी spot में solver क्या करेगा, तो solver पर आधारित trainer इस्तेमाल करें; Riverwise यह नहीं बताएगा। Riverwise दूसरे सवाल के लिए है: *मैं अपने ही हैंड में बार-बार ऐसा क्या करता हूं जिससे पैसा जाता है?* जो खिलाड़ी आज spreadsheet और chatbot से पढ़ाई करते हैं, उनके लिए यह एक फ्री विकल्प है जो गिनती आपके लिए करता है और हैंड आपकी मशीन पर ही रखता है।

<a id="use-cases"></a>
## लोग इसे किस काम में लेते हैं

- **micro और small stakes के लिए AI पोकर कोच।** इंसानी कोच की फ़ीस आपके buy-in से ज़्यादा होती है। Riverwise पहले सौ सवालों के जवाब फ्री में देता है।
- **AI से पोकर हैंड का एनालिसिस, offline।** लोकल model का मतलब है न upload, न अकाउंट, न सब्सक्रिप्शन। ट्रेन में लैपटॉप पर भी चलता है।
- **पोकर हैंड हिस्ट्री के लिए लोकल LLM।** अगर आप पहले से GGUF models चलाते हैं, तो Riverwise को किसी एक से जोड़ दें; डेटाबेस, filters और prompts वह ख़ुद संभाल लेगा।
- **आसान भाषा में पोकर leak finder।** रिपोर्ट बनाने और stats टेबल पढ़ने की बजाय पूछिए "मेरा पैसा कहां जा रहा है"।
- **पोकर स्टडी प्लान।** किसी भी जवाब को checklist में बदलें, जो आपके अगले सेशन के हिसाब से ख़ुद को चेक करती रहे।
- **सेशन के बाद हैंड रिव्यू, टेबल पर कुछ चलाए बिना।** आप सिर्फ़ क्लाइंट के साथ खेलते हैं और उसके बंद होने के बाद पढ़ाई करते हैं।

<a id="faq"></a>
## अक्सर पूछे जाने वाले सवाल (FAQ)

<details>
<summary><b>क्या Riverwise फ्री है?</b></summary>

हां। Riverwise MIT लाइसेंस के तहत फ्री और ओपन सोर्स है: कोई अकाउंट नहीं, कोई ऐड नहीं, कोई पेड प्लान नहीं। लोकल model चलाने का कोई ख़र्च नहीं। अगर आप इसकी जगह API key चुनते हैं, तो जितना इस्तेमाल करें उतना पैसा अपने provider को देते हैं।
</details>

<details>
<summary><b>क्या कोई AI पोकर कोच है जो offline चलता हो?</b></summary>

हां। Riverwise आपके अपने कंप्यूटर पर लोकल GGUF model चलाता है, इसलिए बिना इंटरनेट के जवाब देता है। इंटरनेट सिर्फ़ एक बार चाहिए, model फ़ाइल download करने के लिए।
</details>

<details>
<summary><b>क्या मैं खेलते समय Riverwise इस्तेमाल कर सकता हूं?</b></summary>

नहीं। Riverwise सेशन के बाद का tool है: जब तक किसी watched फ़ोल्डर की हैंड हिस्ट्री फ़ाइल अभी लिखी जा रही है, यह सवाल वाला बॉक्स लॉक रखता है, और सेशन को आख़िरी हैंड के 10 मिनट बाद इम्पोर्ट करता है। जो हैंड आप अभी खेल रहे हैं उसके बारे में किसी भी tool से पूछना real-time assistance है, जिस पर लगभग हर रूम बैन लगाता है।
</details>

<details>
<summary><b>क्या PokerStars, GGPoker और दूसरी पोकर साइट्स पर Riverwise की इजाज़त है?</b></summary>

यह रूम पर निर्भर है, और नियम बदलते रहते हैं, इसलिए पहले रूम का अपना पेज पढ़ें। यह लिखते समय (2026 के आख़िर में) GGPoker, CoinPoker और WPT Global क्लाइंट के साथ चलने वाले third-party tools पर बैन लगाते हैं, PokerStars सिर्फ़ अपनी published लिस्ट वाले tools की इजाज़त देता है (Riverwise नया है और उसमें नहीं है), partypoker tracker HUD पर बैन लगाता है, और बताया जाता है कि Winamax, iPoker, 888poker और WPN / ACR trackers की इजाज़त देते हैं। Riverwise कभी टेबल पर नहीं चलता, लेकिन इससे यह किसी रूम के नियमों से ऊपर नहीं हो जाता। देखें [पोकर रूम और उनके नियम](#rooms)।
</details>

<details>
<summary><b>क्या AI से पोकर हैंड का एनालिसिस करना cheating है?</b></summary>

नहीं, अगर आप यह सेशन के बाद अपने ही हैंड पर करते हैं: यह पढ़ाई है, जैसे किसी कोच के साथ हैंड देखना। यह cheating तब बनता है जब कोई software हैंड के दौरान सलाह दे, आपकी जगह खेले, या ऐसे हैंड इस्तेमाल करे जो आपने नहीं खेले। Riverwise इनमें से कुछ नहीं करता।
</details>

<details>
<summary><b>क्या Riverwise मेरी हैंड हिस्ट्री upload करता है?</b></summary>

नहीं। हैंड एक लोकल SQLite फ़ाइल में सेव होते हैं, और लोकल model के साथ कुछ भी आपके कंप्यूटर से बाहर नहीं जाता। कोई अकाउंट नहीं, कोई telemetry नहीं। अगर आप API key पर स्विच करते हैं, तो आपका सवाल, गिने हुए आंकड़े और ज़्यादा से ज़्यादा 40 हैंड (screen names की जगह सीट के लेबल के साथ) आपके चुने हुए provider को भेजे जाते हैं, और कहीं नहीं।
</details>

<details>
<summary><b>Riverwise के साथ कौन से AI models चलते हैं?</b></summary>

Riverwise लोकल GGUF models और OpenAI-compatible APIs के साथ काम करता है। लोकल इस्तेमाल के लिए, 16 GB RAM वाले कंप्यूटर पर 4-bit में 7 से 9 billion parameters का instruct model एक अच्छा डिफ़ॉल्ट है।
</details>

<details>
<summary><b>पोकर AI को लोकल चलाने के लिए कैसा कंप्यूटर चाहिए?</b></summary>

कम से कम 8 GB RAM, और 16 GB आरामदायक है; ग्राफ़िक्स कार्ड ज़रूरी नहीं। 8 GB या ज़्यादा वाला कार्ड जवाब काफ़ी तेज़ कर देता है। अगर आपकी मशीन बहुत धीमी है, तो इसकी जगह API key इस्तेमाल करें।
</details>

<details>
<summary><b>क्या AI गलत हो सकता है?</b></summary>

हां। आंकड़े आपके डेटाबेस से गिने जाते हैं, इसलिए वे बिल्कुल सही हैं, लेकिन समझाने वाला हिस्सा और सलाह एक language model लिखता है और वे गलत हो सकते हैं, ख़ासकर जब sample छोटा हो। किसी जवाब को अपने हैंड में जांचने का एक सुराग मानें, आख़िरी फ़ैसला नहीं।
</details>

<details>
<summary><b>क्या Riverwise एक solver है? क्या यह GTO जवाब देता है?</b></summary>

नहीं। Riverwise कुछ solve नहीं करता और game-theory-optimal (GTO) खेल का दावा नहीं करता। यह बताता है कि आप क्या करते हैं, कितनी बार, और उसकी क्या कीमत है, और उसकी तुलना आपके अपने डेटाबेस के जीतने वाले विरोधियों से करता है।
</details>

<details>
<summary><b>Riverwise कौन सी हैंड हिस्ट्री पढ़ सकता है?</b></summary>

वर्ज़न 1.0.0 PokerStars, Winamax, iPoker, 888poker और WPN format में टेक्स्ट के रूप में सेव की गई No-Limit Hold'em cash game हैंड हिस्ट्री पढ़ता है। इसे वे फ़ाइलें चाहिए जो आपका क्लाइंट डिस्क पर लिखता है; यह स्क्रीन से कुछ भी capture नहीं करता।
</details>

<details>
<summary><b>सीधे अपने हैंड किसी chatbot में paste क्यों न करें?</b></summary>

कर सकते हैं, एक हैंड के लिए। chatbot सिर्फ़ उतना देखता है जितना आप paste करें, और उसे आपके stats का अंदाज़ा लगाना पड़ता है; Riverwise उन्हें आपके खेले हर हैंड से गिनता है, पढ़ने लायक हैंड चुनता है, और उन्हें आपके कंप्यूटर पर ही रखता है।
</details>

<a id="roadmap"></a>
## Roadmap

- [x] आसान शब्दों में सवाल, follow-up चिप्स, स्टडी प्लान
- [x] एक हैंड के बारे में सवाल
- [x] हर जवाब के सोर्स
- [x] लोकल GGUF models और OpenAI-compatible APIs
- [ ] टूर्नामेंट (MTT और sit-and-go), stacks big blinds में
- [ ] Pot-Limit Omaha
- [ ] और हैंड हिस्ट्री format
- [ ] दो समय-अवधियों की साथ-साथ तुलना
- [ ] जवाब को Markdown या इमेज के रूप में export करना
- [ ] स्पैनिश, अरबी, हिन्दी, चीनी और थाई में इंटरफ़ेस

<a id="built-with"></a>
## किससे बना है

- app, importer और queries के लिए **[Tauri 2](https://tauri.app)** और **Rust**
- हैंड डेटाबेस के लिए **SQLite**, आपकी डिस्क पर एक फ़ाइल
- लोकल GGUF models के bundled runtime के रूप में **[llama.cpp](https://github.com/ggml-org/llama.cpp)**
- इंटरफ़ेस के लिए **TypeScript**

<a id="contributing"></a>
## योगदान करें

बग रिपोर्ट, हैंड हिस्ट्री parsers, prompt में सुधार और अनुवाद, सबका स्वागत है। पहले [CONTRIBUTING.md](CONTRIBUTING.md) पढ़ें; security रिपोर्ट [SECURITY.md](SECURITY.md) के ज़रिए भेजें। बदलाव [CHANGELOG.md](CHANGELOG.md) में दर्ज हैं, और इंटरफ़ेस की spec [design/DESIGN.md](design/DESIGN.md) में है।

<a id="licence"></a>
## लाइसेंस और डिस्क्लेमर

Riverwise [MIT License](LICENSE) के तहत जारी किया गया है।

Riverwise एक स्वतंत्र ओपन-सोर्स प्रोजेक्ट है। इसका PokerStars, GGPoker या किसी भी पोकर रूम से कोई संबंध नहीं है; नाम उनके मालिकों के हैं। "OpenAI-compatible" सिर्फ़ एक API format बताता है; Riverwise का किसी भी AI कंपनी से कोई संबंध नहीं है। इस README में दिए गए आंकड़े सिर्फ़ उदाहरण के लिए हैं।

<a id="responsible-play"></a>
## ज़िम्मेदारी से खेलें

असली पैसों का पोकर वयस्कों के लिए है: 18+, या आपके यहां की कानूनी उम्र। बैठने से पहले अपनी लिमिट तय करें और उन पर टिके रहें। अगर खेल में मज़ा आना बंद हो जाए, तो [BeGambleAware](https://www.begambleaware.org), [GamCare](https://www.gamcare.org.uk) और अमेरिका (United States) में 1-800-GAMBLER से फ्री मदद मिलती है। कुछ देशों में असली पैसों का ऑनलाइन पोकर प्रतिबंधित या गैरकानूनी है; Riverwise एक स्टडी tool है, उन्हीं जगहों पर इस्तेमाल के लिए जहां खेलना कानूनी है।

---

<sub>अगर Riverwise से आपको कोई leak पकड़ने में मदद मिली, तो repo पर एक स्टार दूसरे खिलाड़ियों को इसे ढूंढने में मदद करता है।</sub>

<sub><b>कीवर्ड:</b> AI पोकर कोच, फ्री AI पोकर कोच, पोकर हैंड एनालाइज़र, AI से पोकर हैंड एनालाइज़ करें, पोकर हैंड रिव्यू, पोकर हैंड हिस्ट्री एनालिसिस, पोकर के लिए लोकल LLM, GGUF पोकर असिस्टेंट, ऑफलाइन पोकर कोच, पोकर leak कैसे ढूंढें, पोकर में सुधार कैसे करें, पोकर स्टडी प्लान, पॉट ऑड्स, बैंकरोल मैनेजमेंट, सेशन के बाद पोकर रिव्यू, No-Limit Hold'em कैश गेम, Windows, macOS और Linux के लिए ओपन-सोर्स पोकर सॉफ्टवेयर, AI poker coach, poker hand analyzer।</sub>
