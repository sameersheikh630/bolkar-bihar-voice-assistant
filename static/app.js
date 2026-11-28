const micButton = document.getElementById("micButton");
const micStatus = document.getElementById("micStatus");
const transcript = document.getElementById("transcript");
const language = document.getElementById("language");
const sendButton = document.getElementById("sendButton");
const clearButton = document.getElementById("clearButton");
const responseCard = document.getElementById("responseCard");
const responseText = document.getElementById("responseText");
const responseTitle = document.getElementById("responseTitle");
const checklistWrap = document.getElementById("checklistWrap");
const checklist = document.getElementById("checklist");
const portalLink = document.getElementById("portalLink");
const speakButton = document.getElementById("speakButton");

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
let recognition = null;
let lastReply = "";
let lastLanguage = "hi-IN";

function setStatus(text){ micStatus.textContent = text; }
function speak(text){
  if (!("speechSynthesis" in window)) { setStatus("इस ब्राउज़र में आवाज़ सुनाने की सुविधा उपलब्ध नहीं है।"); return; }
  window.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = language.value;
  utterance.rate = 0.92;
  window.speechSynthesis.speak(utterance);
}
function startListening(){
  if (!SpeechRecognition) {
    setStatus("इस ब्राउज़र में voice input उपलब्ध नहीं है। Chrome/Edge में खोलें या नीचे लिखें।");
    return;
  }
  recognition = new SpeechRecognition();
  recognition.lang = language.value;
  recognition.interimResults = true;
  recognition.continuous = false;
  recognition.maxAlternatives = 3;
  micButton.classList.add("listening");
  setStatus("सुन रहा हूँ… शांत जगह पर धीरे और साफ़ बोलें।");
  let finalText = "";
  recognition.onresult = (event) => {
    let interim = "";
    for (let i = event.resultIndex; i < event.results.length; i++) {
      const part = event.results[i][0].transcript;
      if (event.results[i].isFinal) finalText += part;
      else interim += part;
    }
    transcript.value = (finalText + " " + interim).trim();
  };
  recognition.onerror = (event) => {
    micButton.classList.remove("listening");
    const messages = {
      "not-allowed":"माइक्रोफोन की अनुमति नहीं मिली। Browser settings में अनुमति दें या लिखकर भेजें।",
      "no-speech":"आवाज़ नहीं मिली। माइक्रोफोन के पास बोलकर फिर कोशिश करें।",
      "audio-capture":"माइक्रोफोन नहीं मिला। डिवाइस कनेक्शन जाँचें।",
      "network":"Voice recognition के लिए नेटवर्क उपलब्ध नहीं है।"
    };
    setStatus(messages[event.error] || "आवाज़ समझ नहीं आई। कृपया दोबारा बोलें या लिखें।");
  };
  recognition.onend = () => {
    micButton.classList.remove("listening");
    if (transcript.value.trim()) setStatus("आपकी बात लिख दी गई है। सही हो तो ‘पूछें’ दबाएँ।");
    else setStatus("आवाज़ साफ़ नहीं मिली। थोड़ा धीरे बोलकर फिर कोशिश करें।");
  };
  try { recognition.start(); } catch(e) { micButton.classList.remove("listening"); setStatus("माइक्रोफोन फिर शुरू नहीं हो पाया। दोबारा दबाएँ।"); }
}
async function ask(){
  const message = transcript.value.trim();
  if (!message) { setStatus("पहले बोलें या अपना सवाल लिखें।"); return; }
  sendButton.disabled = true; sendButton.textContent = "जवाब तैयार हो रहा है…";
  try{
    const res = await fetch("/api/ask", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message,language:language.value})});
    const data = await res.json();
    lastReply = data.reply;
    responseTitle.textContent = data.title || "BolKar का जवाब";
    responseText.textContent = data.reply;
    checklist.innerHTML = "";
    (data.items || []).forEach(item => { const li=document.createElement("li"); li.textContent=item; checklist.appendChild(li); });
    checklistWrap.classList.toggle("hidden", !(data.items || []).length);
    if(data.link){portalLink.href=data.link;portalLink.textContent=(data.link_label || "आधिकारिक पोर्टल")+" ↗";portalLink.classList.remove("hidden");}
    else portalLink.classList.add("hidden");
    responseCard.classList.remove("hidden");
    responseCard.scrollIntoView({behavior:"smooth",block:"start"});
    speak(lastReply);
    setStatus("जवाब तैयार है। नीचे सुनें या 🔊 दबाएँ।");
  }catch(e){setStatus("कनेक्शन में समस्या है। कृपया फिर कोशिश करें।");}
  finally{sendButton.disabled=false;sendButton.innerHTML="पूछें <span>→</span>";}
}
micButton.addEventListener("click", startListening);
sendButton.addEventListener("click", ask);
clearButton.addEventListener("click",()=>{transcript.value="";responseCard.classList.add("hidden");setStatus("बोलने के लिए माइक्रोफोन दबाएँ");});
speakButton.addEventListener("click",()=>speak(lastReply));
language.addEventListener("change",()=>{setStatus(language.value==="hi-IN"?"अब हिंदी में बोलें।":"You can now speak in English.");});
transcript.addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&e.key==="Enter")ask();});
