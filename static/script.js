const input = document.getElementById("userText");
const count = document.getElementById("charCount");
const button = document.getElementById("analyseBtn");
const statusBox = document.getElementById("status");
const resultBox = document.getElementById("result");

input.addEventListener("input", () => count.textContent = `${input.value.length} / 1000`);
document.querySelectorAll(".sample").forEach(btn => btn.addEventListener("click", () => {
  input.value = btn.dataset.sample;
  count.textContent = `${input.value.length} / 1000`;
  input.focus();
}));

button.addEventListener("click", async () => {
  const text = input.value.trim();
  resultBox.classList.add("hidden");
  statusBox.textContent = "";
  if (!text) { statusBox.textContent = "Please enter some text first."; input.focus(); return; }

  button.disabled = true;
  button.innerHTML = "Analysing… <span>↻</span>";
  statusBox.textContent = "The AI is reviewing the text. This may take a few seconds.";

  try {
    const response = await fetch("/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({text})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");

    document.getElementById("resultCategory").textContent = data.category;
    document.getElementById("confidenceValue").textContent = `${data.confidence}%`;
    document.getElementById("confidenceBar").style.width = `${data.confidence}%`;
    document.getElementById("explanation").textContent = data.explanation;
    document.getElementById("suggestion").textContent = data.suggestion;
    document.getElementById("disclaimer").textContent = data.disclaimer;
    const badge = document.getElementById("resultBadge");
    badge.textContent = data.category.toUpperCase();
    badge.className = "result-badge " + (data.category === "Hate speech" ? "hate" : data.category === "Offensive language" ? "offensive" : "");
    resultBox.classList.remove("hidden");
    statusBox.textContent = "";
  } catch (error) {
    statusBox.textContent = error.message;
  } finally {
    button.disabled = false;
    button.innerHTML = 'Analyse text <span>→</span>';
  }
});
