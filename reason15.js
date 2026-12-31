// Teaching prompts only. A text match offers alternatives, never a diagnosis.
const paths=[
 ['尺神經','10-0','肘隧道','屈肘或靠肘時，小指及無名指尺側麻木加劇。','若症狀只隨掌根受壓出現，也要比較腕部。','比較手背尺側感覺、手指外展與小指深屈肌力量。'],
 ['尺神經','12-1','Guyon 氏管','掌根受壓時出現尺側手掌麻木或手內在肌無力。','手背尺側也麻時，應往近端追查。','核對感覺與運動分支。不同受壓點可只影響其中一支。'],
 ['尺神經','4-0','頸椎與臂叢近端','症狀延伸至前臂內側，或多條周邊神經支配的肌肉一起無力。','症狀局限於手指時，仍須比較肘與腕部。','由專業人員比較 C8、T1 肌力與感覺。圖中根部身分仍待核。'],
 ['正中神經','12-0','腕隧道','拇指、食指、中指掌側夜間麻醒。','大魚際皮膚也麻或前臂肌力異常時，須比較近端病灶。','比較拇指外展力量、感覺分布及頸部症狀。'],
 ['脛神經','23-0','跗骨隧道','站走時內踝後方至足底麻痛。','若合併小腿無力或腰腿放射痛，須檢查更近端。','比較足底感覺、踝部及腰薦神經功能。動脈初篩未驗證神經受壓。']
]
export function reason15(p){
 const rows=Object.values(p.rows).join(' '),links=paths.filter(([n])=>rows.includes(n))
 if(!links.length)return ''
 return `<section class="reason15"><strong>V15　臨床推理 · 路徑比較</strong>
 <p>依清單提及的神經提供比較。請先選擇人體側別，再開啟局部模型。</p>
 <label>觀察側別　<select id="side15" required><option value="">請選擇</option><option value="1">左側</option><option value="-1">右側</option></select></label>
 ${links.map(([n,k,title,a,b,c],i)=>`<details ${i?'':'open'}><summary>${n} · ${title}</summary><p><b>支持線索</b>　${a}</p><p><b>其他可能</b>　${b}</p><p><b>待確認</b>　${c}</p><button data-reason15="${k}">查看${title} 3D →</button></details>`).join('')}
 <small>模型不能確認壓迫。必要時由醫師評估神經傳導、肌電圖或超音波。若無力快速惡化，請儘速就醫。</small></section>`
}
