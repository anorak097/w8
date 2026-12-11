---
theme: neversink
routerMode: hash
title: \#9 提示詞實作與AI倫理
class: text-center
transition: slide-left
comark: true
slide_info: false
neversink_slug: 'AI 概論與實作體驗 #9 提示詞實作與AI倫理'
---

<h1 style="font-size: 2.5rem; font-weight: bold;">AI 概論與實作體驗</h1>
<h1 style="font-size: 5rem; margin-top: 0px; font-weight: bold;">#9 提示詞實作與AI倫理</h1>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>AI 世代的衝擊</span><span style="font-size: 2rem; color: gray;">真的會取代工程師嗎?</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 50%; padding-right: 20px; box-sizing: border-box;">
            <h2>AI 的發展速度飛快，許多依賴電腦的任務都出現了 AI 的替代方案，像是 AI 剪片、AI 畫圖、AI 寫作等。<br>身為需要坐在電腦前的工程師，又是怎樣的情況呢?</h2><br>
            <div v-click="1"><h1><span style="background:#FFE45E; color:black;">我們來看個例子</span></h1></div>
            <div v-click="2"><h1><br>給你們十分鐘能不能做出剛剛在用的執行檔</h1></div>
		</div>
        <div style="width: 50%; box-sizing: border-box; text-align: center;">
            <img src = "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgJWP8a9vbGKmeUKbagxvtnL6XsYxKaKeQ01Vm8uiQPdkAdpUQtSGaICZO9MY5P-uzPFhJ_i6txSb8aSjOlxNEgMTJEi8bh0QkHNv8L-96G4uERtiwIEDn7F9dj8Vie7_vCLxqOIH6Qtt0B/s800/job_programmer.png">
            大家都說 AI 會取代工程師，但真會如此嗎?
		</div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>AI 真的能取代工程師嗎</span><span style="font-size: 2rem; color: gray;">AI 世代下的工程師</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 73%; padding-right: 20px; box-sizing: border-box;">
            <h2>既然現在 AI 這麼厲害，做這樣一個視覺辨識的小專題需要多久時間?</h2>
            <br><h2 v-click="1">A: 五分鐘左右 (含測試)<p v-click="3"><span style="background:#FFE45E; color:black;">但你能像這樣敘述嗎?</span>
            </p></h2><div v-click="2"><div class="pbox" style="text-align: left; border-radius: 10px; overflow: hidden; background: #1e1e1e; border: 1px solid #3a3a3a;"> <div style="display: flex; justify-content: space-between; align-items: center; padding: 8px 12px; background: #2b2b2b; border-bottom: 1px solid #3a3a3a;"> <span style="color: #aaa; font-size: 14px;">提示詞</span> <button type="button" style="padding: 5px 16px; font-size: 13px; font-weight: 600; cursor: pointer; background: #10a37f; color: #fff; border: 0; border-radius: 999px;" onmouseover="this.style.filter='brightness(1.15)'" onmouseout="this.style.filter=''" onclick="var b=this; navigator.clipboard.writeText(b.closest('.pbox').querySelector('pre').textContent.trim()).then(function(){b.textContent='✓ 已複製';setTimeout(function(){b.textContent='⧉ 複製'},1500)},function(){b.textContent='複製失敗'})">⧉ 複製</button> </div> <pre data-prevent-swipe style="box-sizing: border-box; width: 100%; max-height: 200px; overflow-x: hidden !important; overflow-y: auto; white-space: pre-wrap !important; overflow-wrap: anywhere; margin: 0; padding: 16px; background: #1e1e1e; color: #ddd; border: 0; border-radius: 0; box-shadow: none; font-size: 14px; line-height: 1.6; text-align: left; scrollbar-width: thin; scrollbar-color: #555 #1e1e1e;">
請製作一個「AI 視覺辨識專案」，包含 Python GUI（app.py）與 Arduino UNO R3 程式（vision.ino）。
【GUI】
- 可匯入 Teachable Machine 匯出的 Keras 模型（keras_model.h5、labels.txt）
- 可使用視訊鏡頭或匯入圖片辨識，顯示類別與信心值
- 可選擇序列埠連接 Arduino（115200），並顯示事件紀錄
- 每個類別有可編輯的馬達角度欄位（0~180，留空代表拒絕）
【硬體】
- 按鈕：D2 接 GND（使用 INPUT_PULLUP）
- 單色 LED：D8，串 220Ω 電阻
- 伺服馬達：訊號接 D3
【邏輯】
- 按下按鈕時，依目前辨識結果決定動作
- 二元分類：第一類為「是」，轉到 90 度；第二類為「否」，LED 閃兩下
- 三類以上：各類別轉到不同的指定角度，背景類別視為拒絕
- 信心低於 80% 一律拒絕
- 轉動 3 秒後回到 0 度
【通訊協定】
- Arduino → 電腦：BTN
- 電腦 → Arduino：A<角度> 代表轉動，N 代表拒絕
請附上接線說明、套件安裝方式，程式保持精簡、適合高中生閱讀。
</pre></div></div>
		</div>
        <div style="width: 27%; box-sizing: border-box;"><img src="./public/gui_demo.png"></div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>以行業中人看待 AI 世代</span><span style="font-size: 2rem; color: gray;">必須足夠理解才能善用</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 55%; padding-right: 20px; box-sizing: border-box;">
            <h2>AI 現今還難以完全取代工程師或是其他專業人士的關鍵原因在於，它即使什麼都會，但若是提示詞下得不夠清楚，或需求不夠明確，得出來的結果可能不如預期。</h2><br>
            <div v-click="1"><h1><span style="background:#FFE45E; color:black;">因為有很多你不知道的事</span></h1><br></div><div v-click="2"><h1><span style="background:#FFE45E; color:black;">Python 做 GUI、TensorFlow 模型、序列埠控制 Arduino</span></h1></div>
		</div>
        <div style="width: 45%; box-sizing: border-box; text-align: center;">
            <img src = "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi52RbA-MP8y_gg_uoJuWBpA6vir71rcwcpWUqovWtcx1-pPhQcoFvs-hwQYDkCVEF56KQjVokidAa8-YCYh0jTJzNOls8keTOG7PuzQY9BdHI4jcigcH4PD8SlOrJXTmlV3TvqC02JuLfe/s910/computer_tokui_boy.png">
            各專業科目的知識都需要練習、累積
		</div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>如何下好提示詞</span><span style="font-size: 2rem; color: gray;">必須理解需求與情境</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 65%; padding-right: 20px; box-sizing: border-box;">
            <div style="display: flex; gap: 24px; color: #e6e8eb;">
                <div style="flex: 1;">
          <div style="font-size: 1.05rem; font-weight: bold; text-align: center; margin-bottom: 4px;">硬體專題</div>
          <div style="display: flex; flex-direction: column; gap: 4px; text-align: center;">
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">1</span>找出問題</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">釐清要解決什麼</div>
            </div>
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">2</span>思考如何解決</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">構想解決方向</div>
            </div>
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">3</span>規劃輸入與輸出</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">輸入：感測器、網路／輸出：顯示、執行器</div>
            </div>
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">4</span>比較並選擇最佳方案</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">比較不同元件組合</div>
            </div>
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">5</span>實作</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">組裝硬體並燒錄程式測試</div>
            </div>
          </div>
        </div>
        <div style="flex: 1;">
          <div style="font-size: 1.05rem; font-weight: bold; text-align: center; margin-bottom: 4px;">
            程式設計 <span style="font-size: 0.75rem; font-weight: normal; opacity: 0.6;">(以程式競賽為例)</span>
          </div>
          <div style="display: flex; flex-direction: column; gap: 4px; text-align: center;">
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">1</span>閱讀問題</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">理解題目要求</div>
            </div>
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">2</span>思考演算法</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">構想可行的解法</div>
            </div>
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">3</span>確認輸入輸出</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">格式與範圍限制</div>
            </div>
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">4</span>比較並選擇最佳解法</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">評估時間與空間複雜度</div>
            </div>
            <div style="padding: 4px 6px; border-radius: 8px; background: rgba(255,255,255,0.1); line-height: 1.5;">
              <div style="font-size: 1.5rem; font-weight: bold;"><span style="opacity: 0.6; font-size: 0.8rem; margin-right: 6px;">5</span>實作</div>
              <div style="font-size: 0.75rem; opacity: 0.6;">撰寫程式並測試</div>
            </div>
                </div>
                </div>
            </div>
		</div>
        <div style="width: 35%; box-sizing: border-box; text-align: center;">
            <img src = "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg9BmXcCZP7JZXfgNsAoP6u4ahJmfTN7QPW3pmHJDWH4MviBcRB9RZqC4tJSpvic4SfI460UEVHyEQ1-wVEbtazxqAaNpAWoYgije6l6LBjkUU7Cg28hPyBwH7cb7dRUX2F8lD5j5cDl5dQ/s800/computer_typing_osoi.png">
            拆解問題、需求、情境，才能下出好提示詞
		</div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>驗證 AI 的輸出</span><span style="font-size: 2rem; color: gray;">這也是為什麼仍需要人工參與</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 60%; padding-right: 20px; box-sizing: border-box;">
            <h2>關鍵詞沒下好，或是說不夠全面時，若是 AI 在過程中遇到無法從網路上找到的資訊時，會<span style="background:#FFE45E; color:black;">以 Transformer 的特性</span>，拼出看起來合理但實際上可能不準確的內容，也就是所謂的 <span style="background:#FFE45E; color:black;">AI 幻覺 (AI Hallucination)</span>。</h2><br>
			<h2 v-click="1">除了 AI 幻覺，大型語言模型在<span style="background:#FFE45E; color:black;">處理上下文</span>時也容易產生誤差，好比說前幾天和 AI 討論過的內容，在後續的對話中可能被遺忘或誤解，這也是為什麼 AI 即使能幫工程師省下不少時間，工程師也有可能比之前累。</h2>
		</div>
        <div style="width: 40%; box-sizing: border-box; text-align: center;">
            <img src = "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgfCCzxPKcj_LFrE3HIQRl8SkS3qPueFNxrq0SGXaISENaXOrSEmWOzMq4m1TBT5Tcsu3r6VCuz8s4X6fpLEfbfPa83JV1ldI8zvxgkmfo126N_5WgolS3JWVCPx69uEpwiAMeCR9law3p1/s800/ai_search.png">
            大型語言模型會依據網路上現有的資訊，拼湊出看起來合理的內容，但不一定正確
		</div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>AI 世代中仍要學的事</span><span style="font-size: 2rem; color: gray;">關於程式設計領域</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 60%; padding-right: 20px; box-sizing: border-box;">
            <h2>迴圈、陣列、除錯，AI 一秒就能寫出來。<br>但如果你看不懂原理，就沒辦法判斷它對不對，出錯時也只能一直回頭問 AI。<br>來回消耗的 Token 與時間，是可以避免的浪費。</h2><br>
		</div>
        <div style="width: 40%; box-sizing: border-box; text-align: center;">
            <img src = "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhJ8U6W40P-b5G-bZVOxCVYi_hyphenhyphengmX5TiL_t0o9fbRUWBUxzZYRSGwJvnk_EeMpbgAliS5iJnVB2En7cO4h1_RlJJ1C17phhp9b7xju6R6wF_QlduAEf3JvNsS8UbRPMWvXGSSpJHl5llg/s800/computer_manual_man.png">
            現在的學習是為了在 AI 世代中，能夠更有效率地使用 AI 工具
		</div>
	</div>
</div>

---
transition: slide-left
layout: iframe-right
url: https://en.wikipedia.org/wiki/AI_slop
color: dark
---

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; ">
   <span>AI slop</span><br><span style="font-size: 2rem; color: gray;">AI 時代下的副產物</span>
</h1>
<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <h2><span style="background:#FFE45E; color:black;">AI slop</span> (AI 垃圾內容) 是指利用生成式 AI 大量產出、品質低落且缺乏實質價值的內容。<br>換個角度來看，它可說是生成式 AI 降低創作門檻後，隨之而來的副產物。</h2>
	</div>
</div>

---
transition: slide-left
layout: iframe-right
url: https://en.wikipedia.org/wiki/PHP2Shell
color: dark
---

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; "> <span>AI 帶來的影響</span><br><span style="font-size: 2rem; color: gray;">AI 帶來的其他副產物</span> </h1> <div style="margin-bottom: 10px;"> <div style="width: 100%; display: flex; box-sizing: border-box;"> <h2>2026 年 10 月，研究人員藉助 AI 找出 <span style="background:#FFE45E; color:black;">PHP</span> 核心的兩個重大漏洞（PHP2Shell）。PHP 支撐著<span style="background:#FFE45E; color:black;">全球約七成的網站</span>，各國政府與企業因此緊急修補，部分網站一度下線。這正是 AI 負面影響的例證之一。</h2> </div> </div>