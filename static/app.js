// static/app.js
const form = document.getElementById("plan-form");
const submit = document.getElementById("submit");
const statusEl = document.getElementById("status");
const errorsEl = document.getElementById("errors");
const planEl = document.getElementById("plan");
const shoppingEl = document.getElementById("shopping");
const shoppingTitle = document.getElementById("shopping-title");

function clearOutput() {
  statusEl.textContent = "";
  errorsEl.innerHTML = "";
  planEl.innerHTML = "";
  shoppingEl.innerHTML = "";
  shoppingTitle.hidden = true;
}

function showErrors(messages) {
  errorsEl.innerHTML = "";
  const box = document.createElement("div");
  box.className = "error";
  const heading = document.createElement("strong");
  heading.textContent = "Couldn't build a valid plan:";
  const list = document.createElement("ul");
  messages.forEach((m) => {
    const li = document.createElement("li");
    li.textContent = m;
    list.appendChild(li);
  });
  box.append(heading, list);
  errorsEl.appendChild(box);
}

function renderPlan(plan) {
  planEl.innerHTML = "";
  plan.days.forEach((day) => {
    const card = document.createElement("div");
    card.className = "day";
    const heading = document.createElement("h3");
    heading.textContent = day.day;
    card.appendChild(heading);
    day.meals.forEach((meal) => {
      const row = document.createElement("div");
      row.className = "meal";
      const items = meal.items
        .map((i) => `${i.item.replaceAll("_", " ")} (${i.grams} g)`)
        .join(", ");
      row.textContent = `${meal.name}: ${items}`;
      card.appendChild(row);
    });
    planEl.appendChild(card);
  });
}

function renderShopping(plan) {
  // Add up grams for each item across all seven days.
  const totals = {};
  plan.days.forEach((day) =>
    day.meals.forEach((meal) =>
      meal.items.forEach((i) => {
        totals[i.item] = (totals[i.item] || 0) + i.grams;
      })
    )
  );
  shoppingEl.innerHTML = "";
  Object.entries(totals)
    .sort((a, b) => b[1] - a[1])
    .forEach(([item, grams]) => {
      const li = document.createElement("li");
      li.textContent = item.replaceAll("_", " ");
      li.dataset.total = `${grams} g`;
      shoppingEl.appendChild(li);
    });
  shoppingTitle.hidden = false;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  clearOutput();
  submit.disabled = true;
  statusEl.textContent = "Building your plan... this can take up to a minute.";

  const body = {
    budget: Number(document.getElementById("budget").value),
    diet: document.getElementById("diet").value,
    protein_target: Number(document.getElementById("protein").value),
  };

  try {
    const res = await fetch("/plan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    const data = await res.json();

    if (res.ok) {
      statusEl.textContent = `Plan ready after ${data.attempts} attempt(s).`;
      renderPlan(data.plan);
      renderShopping(data.plan);
    } else if (res.status === 422) {
      // Validator rejected every attempt. Show the rules it broke.
      statusEl.textContent = "";
      const messages = data.detail?.errors
        ?? (Array.isArray(data.detail) ? data.detail.map((d) => d.msg) : [String(data.detail)]);
      showErrors(messages);
    } else {
      statusEl.textContent = "";
      showErrors([typeof data.detail === "string" ? data.detail : "Something went wrong. Try again."]);
    }
  } catch (err) {
    statusEl.textContent = "";
    showErrors(["Network error. Is the server running?"]);
  } finally {
    submit.disabled = false;
  }
});