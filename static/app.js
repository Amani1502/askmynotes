const $ = (id) => document.getElementById(id);

// textContent (not innerHTML) so text from a PDF can never run as code
function add(tag, text, parent, cls) {
  const el = document.createElement(tag);
  el.textContent = text;
  if (cls) el.className = cls;
  parent.appendChild(el);
  return el;
}

async function send(url, options) {
  const res = await fetch(url, options);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error);
  return data;
}

$("upload-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const body = new FormData();
  body.append("pdf", $("pdf").files[0]);
  $("status").textContent = "Reading PDF...";
  $("ask-btn").disabled = true;
  try {
    const d = await send("/upload", { method: "POST", body });
    $("status").textContent = `Ready: ${d.pages} pages, ${d.chunks} chunks.`;
    $("chat").replaceChildren();
    $("ask-btn").disabled = false;
  } catch (err) {
    $("status").textContent = err.message;
  }
});

$("ask-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  if ($("ask-btn").disabled) return;
  const question = $("question").value.trim();
  if (!question) return;
  add("div", question, $("chat"), "msg you");
  const box = add("div", "Thinking...", $("chat"), "msg");
  $("question").value = "";
  $("ask-btn").disabled = true;
  try {
    const d = await send("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });
    box.textContent = d.answer;
    for (const s of d.sources) {
      const det = add("details", "", box);
      add("summary", `Page ${s.page} (match ${s.score})`, det);
      add("p", s.text, det);
    }
  } catch (err) {
    box.textContent = err.message;
  }
  $("ask-btn").disabled = false;
});
