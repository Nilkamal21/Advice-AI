const API = "http://127.0.0.1:5000";

function toggleInterestQuestions() {
  const status = document.getElementById("domainStatus").value;
  document.getElementById("interestQuestions").style.display =
    status === "Decided" ? "none" : "block";
  document.getElementById("chosenDomainBox").style.display =
    status === "Decided" ? "block" : "none";
}

async function submitFirstYear() {
  const data = {
    domain_status: document.getElementById("domainStatus").value,
    chosen_domain: document.getElementById("chosenDomain")?.value,
    coding_experience: document.getElementById("codingExperience").value,
    coding_languages: document.getElementById("codingLanguages").value.split(","),
    learning_style: document.getElementById("learningStyle").value,
    interest_questions: {
      q1: document.getElementById("q1").value,
      q2: document.getElementById("q2").value,
      q3: document.getElementById("q3").value,
      q4: document.getElementById("q4").value,
      q5: document.getElementById("q5").value
    }
  };

  const res = await fetch(`${API}/first-year`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  const json = await res.json();
  renderResult(json);
}

async function submitOtherYears() {
  const data = {
    year: document.getElementById("year").value,
    domain: document.getElementById("domain").value,
    skill_level: document.getElementById("skillLevel").value,
    aptitude_level: document.getElementById("aptitudeLevel").value,
    projects_count: document.getElementById("projectsCount").value,
    project_quality: document.getElementById("projectQuality").value,
    practice_consistency: document.getElementById("practiceConsistency").value,
    internship: document.getElementById("internship").value,
    interview_exposure: document.getElementById("interviewExposure").value
  };

  const res = await fetch(`${API}/career`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  const json = await res.json();
  renderResult(json);
}

function renderResult(data) {
  const box = document.getElementById("result");
  box.classList.remove("hidden");

  const r = data.result;

  // ==========================
  // 🟢 FIRST YEAR UI
  // ==========================
  if (data.year === "1st Year") {
    box.innerHTML = `
      <h2>🌱 First Year – Exploration Guidance</h2>

      <section>
        <p><b>${r.message}</b></p>
      </section>

      ${r.suggested_domains ? `
        <section>
          <h3>🔍 Suggested Domains</h3>
          <div class="cards">
            ${r.suggested_domains.map(d => `<div class="mini-card">${d}</div>`).join("")}
          </div>
        </section>
      ` : ""}

      ${r.why_these_domains ? `
        <section>
          <h3>🤔 Why these domains?</h3>
          <ul>
            ${r.why_these_domains.map(w => `<li>${w}</li>`).join("")}
          </ul>
        </section>
      ` : ""}

      ${r.how_to_explore_next ? `
        <section>
          <h3>🧭 How to explore next</h3>
          <ul>
            ${r.how_to_explore_next.map(h => `<li>${h}</li>`).join("")}
          </ul>
        </section>
      ` : ""}

      ${r.how_to_start_from_zero ? `
        <section>
          <h3>🚀 How to start</h3>
          <ul>
            ${r.how_to_start_from_zero.map(h => `<li>${h}</li>`).join("")}
          </ul>
        </section>
      ` : ""}

      ${r.beginner_projects ? `
        <section>
          <h3>💡 Beginner Projects</h3>
          <div class="cards">
            ${r.beginner_projects.map(p => `<div class="mini-card">${p}</div>`).join("")}
          </div>
        </section>
      ` : ""}

      <section class="info-box">
        <p>${r.important_note}</p>
      </section>
    `;
    return;
  }

  // ==========================
  // 🟠 OTHER YEARS UI
  // ==========================
  box.innerHTML = `
    <h2>📊 Career Guidance Result (${data.year})</h2>

    <div class="badge ${r.readiness_status === "At Risk" ? "risk" : "track"}">
      ${r.readiness_status}
    </div>

    <section>
      <h3>❓ Why this status?</h3>
      <ul>${r.why.map(w => `<li>${w}</li>`).join("")}</ul>
    </section>

    <section>
      <h3>✅ What you should do next</h3>
      <ul class="checklist">
        ${r.what_to_do_next.map(s => `<li>✔ ${s}</li>`).join("")}
      </ul>
    </section>

    <section>
      <h3>💡 Suggested Projects</h3>
      <div class="cards">
        ${r.project_suggestions.map(p => `<div class="mini-card">${p}</div>`).join("")}
      </div>
    </section>

    <section>
      <h3>📘 What to learn in next 4 months</h3>
      <ul>${r.what_to_learn_next_4_months.map(l => `<li>${l}</li>`).join("")}</ul>
    </section>

    <section class="info-box">
      <h3>🧠 DSA Guidance</h3>
      <p>${r.dsa_guidance.daily_target}</p>
    </section>

    <section class="info-box">
      <h3>📐 Aptitude Guidance</h3>
      <p>${r.aptitude_guidance.daily_target}</p>
    </section>

    <section>
      <h3>🎯 Internship Strategy</h3>
      <ul>${r.internship_strategy.how_to_apply.map(i => `<li>${i}</li>`).join("")}</ul>
      <p><b>Weekly plan:</b> ${r.internship_strategy.weekly_plan}</p>
    </section>

    <section>
      <h3>📝 Resume Tips</h3>
      <ul>${r.resume_guidance.map(t => `<li>${t}</li>`).join("")}</ul>
    </section>
  `;
}
