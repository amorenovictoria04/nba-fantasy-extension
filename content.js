function injectPredictions() {
  // Find the two visible scores
  const homeScore = document.querySelector(".matchup-header-container .team-header.home-team .team-score h2");
  const awayScore = document.querySelector(".matchup-header-container .team-header.away-team .team-score h2");
  if (!homeScore || !awayScore) return; // not rendered yet

  [awayScore, homeScore].forEach((score, index) => {
    if (score.parentElement.querySelector(".ai-prediction")) return;

    const prediction = document.createElement("span");
    prediction.className = "ai-prediction";
    prediction.style.fontSize = "0.9rem";
    prediction.style.marginLeft = "6px";
    prediction.style.color = "#666";
    prediction.textContent =
      index === 0 ? "(Pred: 108.7)" : "(Pred: 112.5)";
    score.parentElement.appendChild(prediction);
  });
}

// Run once + re-run after React updates
injectPredictions();
const observer = new MutationObserver(injectPredictions);
observer.observe(document.body, { childList: true, subtree: true });
